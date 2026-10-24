"""Local proofreading UI. Sources stay immutable; reviews are append-only JSONL."""
import argparse
import csv
import io
import json
import mimetypes
import os
import socket
import threading
import uuid
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, parse_qs, unquote

ROOT = Path(__file__).absolute().parent.parent
STATES = {'unreviewed', 'verified', 'needs_review', 'unreadable', 'not_applicable'}


class ReviewStore:
    def __init__(self, records, path):
        self.records = {r['record_id']: r for r in records}
        self.path = Path(path)
        self.lock = threading.Lock()
        self.events = []
        self.latest = {}
        if self.path.exists():
            for line in self.path.read_text(encoding='utf-8').splitlines():
                if line.strip():
                    event = json.loads(line)
                    self.events.append(event)
                    self.latest[event['record_id']] = event

    def save(self, body):
        with self.lock:
            rid = body.get('record_id')
            if rid not in self.records:
                raise ValueError('未知来源格')
            record = self.records[rid]
            latest = self.latest.get(rid)
            revision = latest['revision'] if latest else None
            if body.get('expected_revision') != revision:
                raise Conflict('修订已改变，请刷新并比较后再保存。')
            if body.get('base_fingerprint') != record['base_fingerprint']:
                raise Conflict('来源已更新，请刷新并比较后再保存。')
            value = body.get('value')
            note = body.get('note', '')
            reviewer = body.get('reviewer', '').strip()
            action = body.get('action', 'draft')
            if not isinstance(value, str) or len(value) > 10000 or not isinstance(note, str) or len(note) > 20000:
                raise ValueError('读音或备注格式无效')
            if action not in ('draft', 'confirm'):
                raise ValueError('未知保存方式')
            statuses = {key: body.get(key, 'unreviewed') for key in ('text_status', 'diacritic_status', 'tone_status')}
            if any(v not in STATES for v in statuses.values()):
                raise ValueError('未知校验状态')
            if action == 'confirm':
                statuses = {key: 'not_applicable' if record.get(key) == 'not_applicable' else 'verified'
                            for key in statuses}
            manual_uncertainty = '/?' in value
            if manual_uncertainty:
                statuses = {key: 'not_applicable' if status=='not_applicable' else 'needs_review'
                            for key,status in statuses.items()}
            event = dict(record_id=rid, revision=str(uuid.uuid4()), previous_revision=revision,
                         base_fingerprint=record['base_fingerprint'],
                         old_value=latest['value'] if latest and latest['base_fingerprint'] == record['base_fingerprint'] else record.get('postprocessed_value', record['base_value']),
                         source_base_value=record['base_value'],
                         postprocessing=record.get('postprocessing'),
                         previous_review_value=latest['value'] if latest else None,
                         value=value, note=note, reviewer=reviewer or '未署名', action=action,
                         reviewed_by='human' if action == 'confirm' else None,
                         manual_uncertainty=manual_uncertainty,
                         confirmation_scope='whole_cell' if action == 'confirm' else None,
                         timestamp=datetime.now(timezone.utc).isoformat(), **statuses)
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with self.path.open('a', encoding='utf-8', newline='\n') as handle:
                handle.write(json.dumps(event, ensure_ascii=False) + '\n')
                handle.flush()
            self.events.append(event)
            self.latest[rid] = event
            return event


class Conflict(Exception):
    pass


class ProofHTTPServer(ThreadingHTTPServer):
    # Windows SO_REUSEADDR can allow a second listener to steal requests.
    allow_reuse_address = False

    def server_bind(self):
        if hasattr(socket, 'SO_EXCLUSIVEADDRUSE'):
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


def make_server(root=ROOT, port=8765, reviews=None):
    root = Path(root).absolute()
    records = [json.loads(s) for s in (root / 'data/proof/corpus.jsonl').read_text(encoding='utf-8').splitlines() if s.strip()]
    manifest_path = root / 'data/proof/manifest.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8')) if manifest_path.exists() else {}
    store = ReviewStore(records, reviews or root / 'data/proof/reviews.jsonl')

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def respond(self, code, content, kind='application/json; charset=utf-8', filename=None):
            if not isinstance(content, bytes):
                content = json.dumps(content, ensure_ascii=False).encode('utf-8')
            self.send_response(code)
            self.send_header('Content-Type', kind)
            self.send_header('Content-Length', str(len(content)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            if filename:
                self.send_header('Content-Disposition', f'attachment; filename="{filename}"')
            self.end_headers()
            self.wfile.write(content)

        def do_GET(self):
            parsed = urlsplit(self.path)
            if parsed.path == '/api/server-info':
                return self.respond(200, {'pid': os.getpid(), 'confirmation_scope': 'whole_cell',
                                          'reviewer_required': False, 'manual_uncertainty_marker': '/?',
                                          'confirmed_may_be_uncertain': True,
                                          'postprocessing_rules': manifest.get('postprocessing',{}).get('rule_ids',[])})
            if parsed.path == '/api/corpus':
                return self.respond(200, {'records': records, 'manifest': manifest, 'reviews': store.latest})
            if parsed.path == '/api/reviews':
                return self.respond(200, {'events': store.events})
            if parsed.path == '/api/ocr-export':
                fmt = parse_qs(parsed.query).get('format', ['csv'])[0]
                if fmt not in ('csv', 'jsonl'):
                    return self.respond(400, {'error': '未知导出格式'})
                folder = root / 'data/ocr/snapshots'
                if not (folder / 'current.json').exists():
                    return self.respond(404, {'error': '尚未保存独立OCR快照'})
                sid = json.loads((folder / 'current.json').read_text(encoding='utf-8'))['snapshot_id']
                if len(sid) != 64 or any(c not in '0123456789abcdef' for c in sid):
                    return self.respond(500, {'error': 'OCR快照索引异常'})
                return self.respond(200, (folder / sid / f'ocr.{fmt}').read_bytes(),
                                    'text/csv; charset=utf-8' if fmt == 'csv' else 'application/x-ndjson', f'ocr-source.{fmt}')
            if parsed.path == '/api/export':
                fmt = parse_qs(parsed.query).get('format', ['csv'])[0]
                if fmt == 'history':
                    raw = ''.join(json.dumps(e, ensure_ascii=False) + '\n' for e in store.events).encode('utf-8')
                    return self.respond(200, raw, 'application/x-ndjson', 'review-history.jsonl')
                merged = []
                for r in records:
                    latest = store.latest.get(r['record_id'])
                    conflict = bool(latest and latest['base_fingerprint'] != r['base_fingerprint'])
                    current = None if conflict else latest
                    merged.append(dict(r, current_review=current, stale_review=latest if conflict else None,
                                       source_conflict=conflict,
                                       manual_uncertainty='/?' in (current['value'] if current else r.get('postprocessed_value', r['base_value'])),
                                       current_value=current['value'] if current else r.get('postprocessed_value', r['base_value'])))
                if fmt == 'jsonl':
                    raw = ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in merged).encode('utf-8')
                    return self.respond(200, raw, 'application/x-ndjson', 'proof-current.jsonl')
                if fmt != 'csv':
                    return self.respond(400, {'error': '未知导出格式'})
                output = io.StringIO(newline='')
                writer = csv.writer(output)
                writer.writerow(['record_id', '编号', '词目', '语言点', 'PDF页', '印刷页', '来源原值', '当前读音', '保存方式', '文字状态', '附标状态', '调值状态', '校对者', '备注', 'revision', 'base_fingerprint', 'source_conflict', 'stale_review_value', 'stale_revision','记录类型','来源行','调查点关联状态', '人工存疑'])
                for r in merged:
                    review = r['current_review'] or {}
                    stale = r['stale_review'] or {}
                    writer.writerow([r['record_id'], r['book_entry_id'], r['headword_raw'], r.get('dialect_name', r['dialect_id']), r['pdf_page'], r['printed_page'], r['base_value'], r['current_value'], review.get('action', ''), *[review.get(k, r.get(k, 'unreviewed')) for k in ('text_status', 'diacritic_status', 'tone_status')], review.get('reviewer', ''), review.get('note', ''), review.get('revision', ''), r['base_fingerprint'], r['source_conflict'], stale.get('value', ''), stale.get('revision', ''),r.get('record_type','dialect_reading'),r.get('source_row_number',''),r.get('dialect_association_status',''), '人工存疑'])
                return self.respond(200, output.getvalue().encode('utf-8-sig'), 'text/csv; charset=utf-8', 'proof-current.csv')
            relative = unquote(parsed.path).lstrip('/') or 'proof/index.html'
            if relative == 'proof/':
                relative += 'index.html'
            parts = Path(relative).parts
            if not parts or parts[0] not in ('proof', 'derived') or any(p in ('..', '.') or p.startswith('.') for p in parts):
                return self.respond(404, {'error': '未找到'})
            target = root / relative
            # Resolve only for containment/security; absolute() is used elsewhere for Windows portability.
            try:
                if not target.resolve().is_relative_to(root.resolve()) or not target.is_file():
                    return self.respond(404, {'error': '未找到'})
                raw = target.read_bytes()
            except OSError:
                return self.respond(404, {'error': '未找到'})
            return self.respond(200, raw, mimetypes.guess_type(str(target))[0] or 'application/octet-stream')

        def do_POST(self):
            if urlsplit(self.path).path != '/api/reviews':
                return self.respond(404, {'error': '未找到'})
            origin = self.headers.get('Origin')
            if origin and origin != f'http://{self.headers.get("Host")}':
                return self.respond(403, {'error': '仅允许本页保存'})
            try:
                length = int(self.headers.get('Content-Length', '0'))
                if not 0 < length <= 100000:
                    raise ValueError('请求过大或为空')
                body = json.loads(self.rfile.read(length).decode('utf-8'))
                self.respond(201, store.save(body))
            except Conflict as error:
                self.respond(409, {'error': str(error)})
            except (ValueError, TypeError, AttributeError) as error:
                self.respond(400, {'error': str(error)})

    server = ProofHTTPServer(('127.0.0.1', port), Handler)
    server.review_store = store
    return server


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8765)
    parser.add_argument('--reviews', type=Path)
    parser.add_argument('--open-browser', action='store_true', help='服务就绪后打开本机校对网页')
    args = parser.parse_args()
    server = make_server(port=args.port, reviews=args.reviews)
    print(f'校对网页：http://127.0.0.1:{server.server_port}/proof/ （Ctrl+C 关闭）', flush=True)
    if args.open_browser:
        import webbrowser
        threading.Timer(0.3, lambda: webbrowser.open(f'http://127.0.0.1:{server.server_port}/proof/')).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
