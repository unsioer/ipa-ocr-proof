"""Content-addressed OCR backup; never reads manual CSV or web reviews."""
import csv
import hashlib
import io
import json
from pathlib import Path

ROOT = Path(__file__).absolute().parents[1]


def freeze(root=ROOT):
    records, sources = [], []
    keys = 'record_id book_entry_id headword_raw dialect_id pdf_page printed_page agent_candidate ocr_raw_by_method ocr_raw text_status diacritic_status tone_status status issues reviewer review_date review_scope'.split()
    for path in [root/'data/cells.jsonl', *sorted((root/'data/ocr/pages').glob('p*/cells.jsonl'))]:
        raw = path.read_bytes()
        sources.append(dict(path=path.relative_to(root).as_posix(), sha256=hashlib.sha256(raw).hexdigest()))
        for line in raw.decode('utf-8-sig').splitlines():
            if not line.strip(): continue
            cell = json.loads(line)
            if 'agent_candidate' not in cell: continue
            records.append(dict({k: cell[k] for k in keys if k in cell}, source_path=path.relative_to(root).as_posix()))
    assert len(records) == len({r['record_id'] for r in records})
    payload = ''.join(json.dumps(r, ensure_ascii=False, sort_keys=True)+'\n' for r in records).encode('utf-8')
    sid = hashlib.sha256(payload).hexdigest()
    folder = root/'data/ocr/snapshots'/sid
    folder.mkdir(parents=True, exist_ok=True)
    output = io.StringIO(newline='')
    writer = csv.writer(output)
    writer.writerow(['record_id', '编号', '词目', '语言点', 'PDF页', '印刷页', 'OCR候选', 'OCR初读及独立引擎', '来源文件'])
    for r in records:
        writer.writerow([r.get(k, '') for k in keys[:6]]+[r['agent_candidate'], json.dumps(r.get('ocr_raw_by_method', {'local_ocr': r.get('ocr_raw', '')}), ensure_ascii=False), r['source_path']])
    files = {'ocr.jsonl': payload, 'ocr.csv': output.getvalue().encode('utf-8-sig')}
    manifest = dict(snapshot_id=sid, records=len(records), sources=sources,
                    policy='OCR only; excludes manual working CSV and web reviews; never overwrite existing snapshots',
                    files={name: hashlib.sha256(raw).hexdigest() for name, raw in files.items()})
    files['manifest.json'] = (json.dumps(manifest, ensure_ascii=False, indent=2)+'\n').encode('utf-8')
    for name, raw in files.items():
        target = folder/name
        if target.exists():
            assert target.read_bytes() == raw, f'OCR snapshot changed: {target}'
        else:
            with target.open('xb') as handle: handle.write(raw)
    (folder.parent/'current.json').write_text(json.dumps(dict(snapshot_id=sid, records=len(records)))+'\n', encoding='utf-8')
    return dict(snapshot_id=sid, records=len(records))


if __name__ == '__main__':
    print(json.dumps(freeze()))
