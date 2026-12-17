"""Local and collaborative proofreading UI with immutable corpus sources."""
import argparse
import csv
import copy
import html
import errno
import hashlib
import io
import json
import mimetypes
import os
import re
import runpy
import shutil
import socket
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
import traceback
import unicodedata
import uuid
import weakref
from collections import Counter, OrderedDict
from contextlib import contextmanager, nullcontext
from functools import lru_cache
from http.cookies import CookieError, SimpleCookie
from types import SimpleNamespace
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, parse_qs, unquote

from postprocess_ipa import normalize_current_reading

ROOT = Path(__file__).absolute().parent.parent
STATES = {'unreviewed', 'verified', 'needs_review', 'unreadable', 'not_applicable'}
BLANK_VALUE = re.compile(r'[\s\u200b\ufeff]*')
IPA_WEBFONT = 'CharisSIL-Regular-6.200.woff2'
FRONTEND_FILES = ('index.html', 'style.css', 'ipa-symbols.js', 'app.js', 'live-reload.js', 'theme.js', 'theme.css', IPA_WEBFONT)
SESSION_COOKIE = 'yi_proof_session'
BUILD_INPUTS = (
    'scripts/build_proof_corpus.py', 'scripts/postprocess_ipa.py',
    'scripts/parse_phonology.py', 'scripts/finalize_ocr_batch.py',
    'scripts/freeze_ocr_results.py', 'scripts/build_ipa_palette.py',
    'data/excel_csv/词汇表.csv', 'data/excel_csv/音系.csv',
    'data/phonology_rules.json', 'data/cells.jsonl', 'data/revisions.jsonl',
)


def input_diagnostics(value, dialect):
    from parse_phonology import parse_cell
    from postprocess_ipa import context
    if not isinstance(value, str) or len(value) > 10000:
        raise ValueError('读音过长或格式无效')
    issues = []
    glyphs = sorted(set(value).intersection('γɣɤɒɑAᴀɿʅɷʌȵɬçuɯ'))
    if glyphs:
        issues.append(dict(code='LEGACY_GLYPH_CHECK', message='请对照原书区分字形：' + '、'.join(glyphs)))
    marks = sorted({c for c in value if unicodedata.combining(c)})
    if marks:
        issues.append(dict(code='DIACRITIC_ENCODING_CHECK', message='请核对附标位置及编码：' +
                           '、'.join(f'◌{c} (U+{ord(c):04X})' for c in marks)))
    rules, inventories, _, _ = context()
    for warning in parse_cell(value, dialect, inventories, rules)['warnings']:
        start, end = warning.get('span', (0, 0))
        fragment = value[start:end]
        issues.append(dict(code=warning['code'], message=(fragment + '：' if fragment else '') + warning['message']))
    return dict(issues=issues)


def file_stamp(path):
    try:
        info = path.stat()
    except FileNotFoundError:
        return None
    return info.st_mtime_ns, info.st_size, info.st_ino


def build_input_stamps(root):
    stamps = {root / name: file_stamp(root / name) for name in BUILD_INPUTS}
    page_files = {'manifest.json', 'cells.jsonl', 'revisions.jsonl', 'layout_revisions.jsonl'}
    for page in sorted((root / 'data/ocr/pages').glob('p[0-9][0-9][0-9][0-9]')):
        try:
            with os.scandir(page) as entries:
                for entry in entries:
                    if entry.name in page_files:
                        info = entry.stat()
                        stamps[page / entry.name] = info.st_mtime_ns, info.st_size, info.st_ino
        except FileNotFoundError:
            continue  # A page folder may be replaced during the scan.
    for path in (root / 'data/ocr/runs').glob('body*/metadata-status-overrides.jsonl'):
        stamps[path] = file_stamp(path)
    return stamps


def code_digest(folder, names):
    digest = hashlib.sha256()
    for name in names:
        digest.update(name.encode())
        try:
            digest.update(hashlib.sha256((folder / name).read_bytes()).digest())
        except OSError:
            digest.update(b'missing')
    return digest.hexdigest()


class ReviewStore:
    def __init__(self, records, path, read_record=None):
        self.records = {r['record_id']: r for r in records}
        self.read_record = read_record or self.records.__getitem__
        self.path = Path(path)
        self.lock = threading.Lock()
        self.retired = False
        self.events = []
        self.latest = {}
        self.by_record = {}
        self.review_stamp = None
        self.external_review_update = False
        self.reload_reviews()

    def reload_reviews(self):
        stamp = file_stamp(self.path)
        if stamp == self.review_stamp:
            return False
        events, latest, by_record = [], {}, {}
        if stamp is not None:
            for line in self.path.read_text(encoding='utf-8').splitlines():
                if line.strip():
                    event = json.loads(line)
                    record_id = event['record_id']
                    events.append(event)
                    latest[record_id] = event
                    by_record.setdefault(record_id, []).append(event)
        if file_stamp(self.path) != stamp:
            raise Reloading
        self.events, self.latest, self.by_record = events, latest, by_record
        self.review_stamp = stamp
        return True

    def save(self, body):
        with self.lock:
            if self.retired:
                raise Reloading
            try:
                if self.reload_reviews():
                    # The watcher will refresh other open pages too.
                    self.external_review_update = True
            except (OSError, ValueError, KeyError) as error:
                raise Reloading from error
            rid = body.get('record_id')
            if rid not in self.records:
                raise ValueError('未知来源格')
            record = self.read_record(rid)
            latest = self.latest.get(rid)
            revision = latest['revision'] if latest else None
            if body.get('expected_revision') != revision:
                raise Conflict('修订已改变，请刷新并比较后再保存。')
            if body.get('base_fingerprint') != record['base_fingerprint']:
                raise Conflict('来源已更新，请刷新并比较后再保存。')
            event = review_event(record, latest, body, body.get('reviewer', '').strip())
            if unchanged_confirmation(latest, event):
                return dict(latest, unchanged=True)
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with self.path.open('a', encoding='utf-8', newline='\n') as handle:
                handle.write(json.dumps(event, ensure_ascii=False) + '\n')
                handle.flush()
            self.review_stamp = file_stamp(self.path)
            self.events.append(event)
            self.latest[rid] = event
            self.by_record.setdefault(rid, []).append(event)
            return event


def review_event(record, latest, body, reviewer):
    value = body.get('value')
    note = body.get('note', '')
    action = body.get('action', 'draft')
    rid = record['record_id']
    revision = latest['revision'] if latest else None
    if not isinstance(value, str) or len(value) > 10000 or not isinstance(note, str) or len(note) > 20000:
        raise ValueError('读音或备注格式无效')
    value = normalize_current_reading(value)
    if len(value) > 10000:
        raise ValueError('规范化后的读音过长')
    if action not in ('draft', 'confirm'):
        raise ValueError('未知保存方式')
    statuses = {key: body.get(key, 'unreviewed') for key in ('text_status', 'diacritic_status', 'tone_status')}
    if any(v not in STATES for v in statuses.values()):
        raise ValueError('未知校验状态')
    if action == 'confirm':
        statuses = {key: 'not_applicable' if record.get(key) == 'not_applicable' else 'verified'
                    for key in statuses}
    chinese_loanword = body.get('chinese_loanword', (latest or {}).get('chinese_loanword', False))
    if not isinstance(chinese_loanword, bool):
        raise ValueError('汉借词标记须为布尔值')
    manual_uncertainty = '/?' in value
    if manual_uncertainty:
        statuses = {key: 'not_applicable' if status=='not_applicable' else 'needs_review'
                    for key,status in statuses.items()}
    return dict(record_id=rid, revision=str(uuid.uuid4()), previous_revision=revision,
                 base_fingerprint=record['base_fingerprint'],
                 old_value=latest['value'] if latest and latest['base_fingerprint'] == record['base_fingerprint'] else record.get('postprocessed_value', record['base_value']),
                 source_base_value=record['base_value'],
                 postprocessing=record.get('postprocessing'),
                 previous_review_value=latest['value'] if latest else None,
                 value=value, note=note, reviewer=reviewer or '未署名', action=action,
                 reviewed_by='human' if action == 'confirm' else None,
                 manual_uncertainty=manual_uncertainty, chinese_loanword=chinese_loanword,
                 confirmation_scope='whole_cell' if action == 'confirm' else None,
                 timestamp=datetime.now(timezone.utc).isoformat(), **statuses)


def confirmation_key(event):
    return (event.get('base_fingerprint'), event.get('text_status'), event.get('diacritic_status'),
            event.get('tone_status'), normalize_current_reading(event['value']),
            event.get('note', ''), event.get('chinese_loanword', False))


def unchanged_confirmation(latest, event):
    return (bool(latest) and latest.get('action') == event['action'] == 'confirm'
            and confirmation_key(latest) == confirmation_key(event))


def substantive_history(events):
    latest_confirmation = {}
    skipped_revisions = {}
    for event in events:
        if event['action'] == 'confirm':
            rid = event['record_id']
            signature = confirmation_key(event)
            latest = latest_confirmation.get(rid)
            if latest and latest[0] == signature:
                skipped_revisions[event['revision']] = latest[1]
                continue
            latest_confirmation[rid] = signature, event['revision']
        links = {key: skipped_revisions[event[key]]
                 for key in ('previous_revision', 'previous_shared_revision')
                 if event.get(key) in skipped_revisions}
        yield dict(event, **links) if links else event


class Conflict(Exception):
    pass


class Reloading(Exception):
    pass


class Unauthorized(Exception):
    pass


class ExportIndex:
    """Spool complete events in a private temporary file, in one read transaction."""
    def __init__(self, file, events):
        self.file = file
        self.offsets = {}
        for event in events:
            self.offsets[event['record_id']] = file.tell()
            file.write(json.dumps(event, ensure_ascii=False).encode('utf-8') + b'\n')

    def get(self, rid):
        if rid in self.offsets:
            self.file.seek(self.offsets[rid])
            return json.loads(self.file.readline())


def navigation_generation(connection):
    row = connection.execute("SELECT value FROM settings WHERE `key`='navigation_generation'").fetchone()
    return int(row['value']) if row else None


class Navigation:
    """One immutable generation of shared readings. Memoize only public filters."""
    def __init__(self, generation, seq, latest, previous=None, changed=()):
        self.generation, self.seq, self.latest = generation, seq, latest
        self.lock = threading.Lock()
        self.filters = OrderedDict()
        if previous:
            with previous.lock:
                for key, summaries in previous.filters.items():
                    self.filters[key] = {k: v for k, v in summaries.items() if k not in changed}

    def summaries(self, catalog, opts):
        if opts['filter'] == 'drafts':
            return None
        # Cache completed summaries, never a regex callable with an expired deadline.
        key = ('regex_match' in opts, tuple(sorted((k,v) for k,v in opts.items() if k != 'regex_match')))
        with self.lock:
            cached = self.filters.get(key, {})
            if len(cached) == len(catalog.words):
                self.filters.move_to_end(key)
                return cached
        # Compute outside the lock. An old reader can publish only to its own generation.
        result = {k: cached[k] if k in cached else catalog.word_summary(k, rows, opts)
                  for k, rows in catalog.words.items()}
        with self.lock:
            self.filters[key] = result
            self.filters.move_to_end(key)
            if len(self.filters) > 4:
                self.filters.popitem(last=False)
        return result


class CollaborationStore:
    def __init__(self, records, database, corpus_version, read_record=None):
        self.records = {r['record_id']: r for r in records}
        self.read_record = read_record or self.records.__getitem__
        self.database = database
        self.corpus_version = corpus_version
        self.navigation_lock = threading.Lock()
        self.navigation = None
        self.lock = threading.Lock()
        self.retired = False

    @staticmethod
    def event(row):
        return json.loads(row['payload']) if row else None

    def reading_index(self, connection, include_reviewer=False, events=None):
        # Both browsing and wide export only need the effective reading and conflict state.
        latest = {}
        if events is None:
            events = self.database.iter_current_confirmations(connection)
        for event in events:
            rid = event['record_id']
            record = self.records.get(rid)
            if record is None:
                continue
            valid = event['base_fingerprint'] == record['base_fingerprint']
            item = dict(base_fingerprint=record['base_fingerprint'] if valid else event['base_fingerprint'],
                        action=event['action'], value=event['value'])
            if include_reviewer:
                item.update(author_id=event.get('author_id'), reviewer=event.get('reviewer'),
                            timestamp=event.get('timestamp'))
            latest[record['record_id']] = item
        return latest

    def navigation_snapshot(self, connection):
        # All reads in the caller's repeatable-read transaction. Without the SQL
        # migration (including local SQLite) preserve the uncached behaviour.
        with self.navigation_lock:
            generation = navigation_generation(connection)
            old = self.navigation
            if generation is None:
                return Navigation(None, 0, self.reading_index(connection, True))
            if old and old.generation == generation:
                return old
            current = None
            if old and 0 < generation - old.generation <= 256:
                rows = list(connection.execute(
                    'SELECT seq,payload,user_id FROM review_events WHERE seq>? AND shared=1 '
                    'ORDER BY seq LIMIT 257', (old.seq,)))
                # Updates, deletions and out-of-order commits increment the counter
                # without a matching new seq. Rebuild rather than trust stale values.
                if len(rows) == generation - old.generation:
                    updates = self.reading_index(connection, True, map(self.database.attributed_event, rows))
                    changed = {self.records[rid]['book_entry_id'] for rid in updates}
                    current = Navigation(generation, rows[-1]['seq'], old.latest | updates, old, changed)
            if current is None:
                seq = connection.execute('SELECT COALESCE(MAX(seq),0) AS seq FROM review_events WHERE shared=1').fetchone()['seq']
                current = Navigation(generation, seq, self.reading_index(connection, True))
            if old is None or old.generation < generation:
                self.navigation = current
            return current

    def browse_view(self, connection, user_id, query):
        navigation = self.navigation_snapshot(connection)
        drafts = set()
        if query.get('filter', [''])[0] == 'drafts':
            drafts = {row['record_id'] for row in connection.execute(
                'SELECT record_id FROM drafts WHERE user_id=?', (user_id,))}
        return SimpleNamespace(latest=navigation.latest, drafts=drafts, events=(), navigation=navigation)

    @contextmanager
    def export_view(self, fmt, user_id):
        if fmt == 'wide':
            with self.database.connect() as connection:
                latest = self.reading_index(connection)
            yield SimpleNamespace(latest=latest)
            return
        with tempfile.TemporaryFile() as file:
            with self.database.connect() as connection:
                read = getattr(connection, 'stream', connection.execute)
                if fmt == 'history':
                    rows = read('SELECT payload,user_id FROM review_events WHERE shared=1 OR user_id=? '
                                'ORDER BY seq', (user_id,))
                    yield SimpleNamespace(events=map(self.database.attributed_event, rows))
                    return
                if fmt == 'drafts':
                    rows = read('SELECT payload,review_events.user_id FROM drafts JOIN review_events '
                                'USING(revision) WHERE drafts.user_id=?', (user_id,))
                    yield SimpleNamespace(drafts=map(self.database.attributed_event, rows))
                    return
                latest = ExportIndex(file, self.database.iter_current_confirmations(connection))
            yield SimpleNamespace(latest=latest)

    def view(self, connection, user_id, *, record_id=None, word_ids=None, history=False, personal=True):
        latest, drafts, events = {}, {}, []
        if not history and record_id is None:
            latest = self.database.current_confirmations(connection, word_ids)
            if personal:
                scope = '' if word_ids is None else ' AND drafts.record_id IN (' + ','.join('?' for _ in word_ids) + ')'
                mine = connection.execute('SELECT payload,review_events.user_id FROM drafts JOIN review_events USING(revision) '
                                          'WHERE drafts.user_id=?' + scope, (user_id, *(word_ids or ())))
                drafts = {event['record_id']: event for event in map(self.database.attributed_event, mine)}
        else:
            sql = 'SELECT payload,user_id FROM review_events WHERE (shared=1 OR user_id=?)'
            params = (user_id,)
            if record_id is not None:
                sql += ' AND record_id=?'
                params += (record_id,)
            events = list(map(self.database.attributed_event, connection.execute(sql + ' ORDER BY seq', params)))
        return SimpleNamespace(latest=latest, drafts=drafts, events=events)

    def save(self, body, token):
        with self.lock, self.database.connect(write=True) as connection:
            if self.retired:
                raise Reloading
            user = self.database.session_user(connection, token)
            if user is None:
                raise Unauthorized
            if body.get('expected_author_id', user['id']) != user['id']:
                raise Conflict('登录账号已更换，请切回原账号，或打开新页面重新开始。')
            if body.get('action') == 'discard_draft':
                rid = body.get('record_id')
                if rid not in self.records or 'expected_draft_revision' not in body:
                    raise ValueError('草稿位置或版本缺失。')
                key = (user['id'], rid)
                row = connection.execute('SELECT revision FROM drafts WHERE user_id=? AND record_id=?', key).fetchone()
                if (row['revision'] if row else None) != body['expected_draft_revision']:
                    raise Conflict('个人草稿已更新，请刷新后再放弃。')
                if row:
                    connection.execute('DELETE FROM drafts WHERE user_id=? AND record_id=? AND revision=?',
                                       (*key, row['revision']))
                return {'discarded': True}
            if body.get('expected_corpus_version') != self.corpus_version:
                raise Conflict('语料版本已更新，请比较最新来源和默认读音后再保存。')
            rid = body.get('record_id')
            if rid not in self.records:
                raise ValueError('未知来源格')
            record = self.read_record(rid)
            if body.get('base_fingerprint') != record['base_fingerprint']:
                raise Conflict('来源已更新，请比较最新来源后再保存。')
            latest = self.event(connection.execute(
                'SELECT payload FROM review_events WHERE record_id=? AND shared=1 ORDER BY seq DESC LIMIT 1',
                (rid,)).fetchone())
            draft = self.event(connection.execute(
                'SELECT payload FROM drafts JOIN review_events USING(revision) '
                'WHERE drafts.user_id=? AND drafts.record_id=?', (user['id'], rid)).fetchone())
            revision = latest['revision'] if latest else None
            draft_revision = draft['revision'] if draft else None
            if body.get('expected_revision') != revision or body.get('expected_draft_revision') != draft_revision:
                raise Conflict('共享确认或你的草稿已变动，请比较最新版本后再保存。')
            action = body.get('action', 'draft')
            event = review_event(record, (draft or latest) if action == 'draft' else latest, body, user['name'])
            event.update(author_id=user['id'], previous_shared_revision=revision,
                         previous_draft_revision=draft_revision, corpus_version=self.corpus_version)
            if unchanged_confirmation(latest, event):
                if draft_revision is not None:
                    connection.execute('DELETE FROM drafts WHERE user_id=? AND record_id=? AND revision=?',
                                       (user['id'], rid, draft_revision))
                return dict(latest, unchanged=True)
            self.database.add_event(connection, event)
            return event


class Presence:
    """Short-lived, per-tab activity. This state is kept out of the review database."""

    def __init__(self, records, clock=time.monotonic, ttl=20):
        self.records = records
        self.clock = clock
        self.ttl = ttl
        self.tabs = {}
        self.lock = threading.Lock()

    def update(self, user, body):
        tab = body.get('tab_id')
        sequence = body.get('sequence')
        activity = body.get('activity')
        record_id = body.get('record_id')
        if not isinstance(tab, str) or not re.fullmatch(r'[0-9a-f]{32}', tab):
            raise ValueError('协作页面标识无效。')
        if type(sequence) is not int or not 0 < sequence <= 2**53 - 1:
            raise ValueError('协作状态序号无效。')
        if activity not in ('viewing', 'editing', 'away'):
            raise ValueError('协作状态无效。')
        if ((record_id is not None and (not isinstance(record_id, str) or record_id not in self.records))
                or (activity == 'editing' and record_id is None) or (activity == 'away' and record_id is not None)):
            raise ValueError('协作状态的来源格无效。')

        with self.lock:
            now = self.clock()
            self.tabs = {key: state for key, state in self.tabs.items() if state['expires'] > now}
            user_id = user['id']
            key = (user_id, tab)
            prior = self.tabs.get(key)
            if prior is None:
                own_tabs = [entry for entry in self.tabs if entry[0] == user_id]
                if len(own_tabs) >= 32:
                    del self.tabs[min(own_tabs, key=lambda entry: self.tabs[entry]['expires'])]
            # Keep away entries until expiry so a delayed heartbeat cannot reopen the tab.
            if prior is None or sequence > prior['sequence']:
                self.tabs[key] = dict(name=user['name'], sequence=sequence, expires=now + self.ttl,
                                      activity=activity, record_id=record_id)

            online = set()
            peers = {}
            for (peer_id, _), state in self.tabs.items():
                if state['activity'] == 'away':
                    continue
                online.add(peer_id)
                peer = peers.setdefault(peer_id, dict(name=state['name'], cells={}))
                rid = state['record_id']
                if rid is not None and (rid not in peer['cells'] or state['activity'] == 'editing'):
                    record = self.records[rid]
                    peer['cells'][rid] = dict(record_id=rid, activity=state['activity'],
                                              headword=record['headword_raw'], pdf_page=record['pdf_page'],
                                              printed_page=record.get('printed_page'),
                                              dialect_id=record.get('dialect_id'), dialect_name=record.get('dialect_name'),
                                              source_row_number=record.get('source_row_number'))
            users = [dict(id=uid, name=peer['name'], cells=list(peer['cells'].values()))
                     for uid, peer in sorted(peers.items())]
            return dict(online_count=len(online),
                        self_location=next((entry for entry in users if entry['id'] == user_id), None),
                        peers=[entry for entry in users if entry['id'] != user_id])


def regex_matcher(pattern):
    import regex

    try:
        compiled = regex.compile(pattern, regex.IGNORECASE)
    except regex.error as error:
        raise ValueError(f'正则表达式无效：{error}') from error
    deadline = time.monotonic() + 3

    @lru_cache(maxsize=32768)
    def matches(text):
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise ValueError('正则搜索超时，请简化表达式或缩小筛选范围。')
        try:
            return compiled.search(text, timeout=min(remaining, 0.025)) is not None
        except TimeoutError as error:
            raise ValueError('正则搜索超时，请简化表达式或缩小筛选范围。') from error

    return matches


class Catalog:
    """Query on the server; send only a small index/one word/one cell at a time."""
    CELL_FIELDS = ('record_id book_entry_id headword_raw dialect_id dialect_name pdf_page printed_page page_series word_column '
                   'bbox_image polygon_image image_size bbox_pdf crop_path page_image layout_status text_status diacritic_status '
                   'tone_status blank_status base_value base_provenance base_fingerprint postprocessed_value record_type '
                   'source_row_number dialect_association_status context_crop_path layout_geometry_status ai_revision').split()
    REVIEW_FIELDS = ('record_id revision previous_revision base_fingerprint value note reviewer action reviewed_by '
                     'timestamp text_status diacritic_status tone_status manual_uncertainty chinese_loanword author_id previous_shared_revision').split()

    def __init__(self, records, store, read_record=None):
        self.store = store
        self.read_record = read_record
        self.words = {}
        dialects = {}
        for record in records:
            self.words.setdefault(record['book_entry_id'], []).append(record)
            did = record.get('dialect_id')
            if did and record.get('dialect_association_status') != 'not_asserted_source_position_only':
                dialects.setdefault(did, record.get('dialect_name') or did)
        self.dialects = [dict(id=did, label=dialects[did]) for did in sorted(dialects)]
        # OCR rows can interleave word columns. Navigate in the displayed word order.
        self.records = [record for rows in self.words.values() for record in rows]
        self.printed_pages = {str(r['printed_page']) for r in self.records if r.get('printed_page') is not None}
        self.human_ids = {r['record_id'] for r in self.records
                          if re.search('human|manual|人工',str(r.get('base_provenance','')),re.I)}
        self.positions = {record['record_id']: i for i, record in enumerate(self.records)}
        self.normalize_shared = lru_cache(maxsize=90000)(normalize_current_reading)

    @staticmethod
    def reviewer_key(review):
        if not review or review.get('action') != 'confirm':
            return ''
        author = review.get('author_id')
        if author:
            return 'account:' + str(author)
        return 'name:' + (review.get('reviewer') or '未署名')

    def reviewer_options(self, latest):
        return self.reviewer_pairs(latest.items())

    def reviewer_pairs(self, pairs):
        reviewers = {}
        for rid, review in pairs:
            pos = self.positions.get(rid)
            if pos is None or self.records[pos]['base_fingerprint'] != review['base_fingerprint']:
                continue
            key = self.reviewer_key(review)
            if key:
                label = review.get('reviewer') or key.split(':', 1)[1]
                timestamp = review.get('timestamp') or ''
                if key not in reviewers or timestamp > reviewers[key][0]:
                    reviewers[key] = (timestamp, label)
        options = [dict(id=key, label=label) for key, (_, label) in reviewers.items()]
        labels = Counter(option['label'] for option in options)
        for option in options:
            if labels[option['label']] > 1:
                option['label'] += f"（{option['id'].split(':', 1)[1]}）"
        return sorted(options, key=lambda option: (option['label'].casefold(), option['id']))

    @staticmethod
    def options(query):
        opts={k:query.get(k,[default])[0] for k,default in [('q',''),('kind','all'),('filter','all'),('page','all'),('exclude_blank','1')]}
        opts['dialect'] = query.get('dialect', [''])[0]
        opts['reviewer'] = query.get('reviewer', [''])[0]
        if opts['dialect'] and not re.fullmatch(r'[0-9]{1,3}', opts['dialect']):
            raise ValueError('调查点编号无效')
        if len(opts['reviewer']) > 250:
            raise ValueError('校对者筛选条件过长')
        opts['q'] = unicodedata.normalize('NFD', opts['q'].replace('\u0331', '\u0320'))
        regex_mode = query.get('regex', ['0'])[0]
        if regex_mode not in ('0', '1'):
            raise ValueError('正则筛选格式无效')
        if regex_mode == '1':
            if len(opts['q']) > 500:
                raise ValueError('正则表达式最多 500 个字符。')
            if opts['q']:
                opts['regex_match'] = regex_matcher(opts['q'])
        else:
            opts['q'] = normalize_current_reading(opts['q'].strip().lower())
        if len(opts['q'])>500 or opts['kind'] not in ('all','human','ocr','notes') or opts['filter'] not in ('all','issues','edited','manual-doubt','confirmed','pending','ai','drafts'):
            raise ValueError('未知筛选条件')
        if opts['page']!='all' and not opts['page'].isdigit():raise ValueError('页码格式无效')
        if opts['exclude_blank'] not in ('0','1'):raise ValueError('空白筛选格式无效')
        return opts

    def state(self,r):
        latest=self.store.latest.get(r['record_id'])
        conflict=bool(latest and latest['base_fingerprint']!=r['base_fingerprint'])
        review=None if conflict else latest
        if hasattr(self.store, 'navigation'):
            value=self.normalize_shared(review['value'] if review else r.get('postprocessed_value', r['base_value']))
        else:
            value=current_reading(r, review)
        return latest,review,conflict,value

    def in_scope(self,r,opts,value,review):
        if opts['page']!='all' and str(r['pdf_page'])!=opts['page']:return False
        note=r.get('dialect_association_status')=='not_asserted_source_position_only'
        if opts['dialect'] and (note or r.get('dialect_id') != opts['dialect']):
            return False
        if opts['reviewer'] and self.reviewer_key(review) != opts['reviewer']:
            return False
        human=r['record_id'] in self.human_ids
        kind=opts['kind']
        if not (kind=='all' or kind=='notes' and note or kind=='human' and human or kind=='ocr' and not human and not note):return False
        if opts['q']:
            fields = (r['book_entry_id'], r['headword_raw'], r['record_id'], value)
            match = opts.get('regex_match')
            if match:
                return any(match(unicodedata.normalize('NFD', str(field or ''))) for field in fields)
            return any(opts['q'] in unicodedata.normalize('NFD', str(field or '').lower()) for field in fields)
        return True

    def matches_status(self,r,status,latest,conflict,value,confirmed):
        return (status=='all' or status=='issues' and (r.get('issues') or conflict or '/?' in value)
                or status=='manual-doubt' and '/?' in value or status=='edited' and latest is not None
                or status=='drafts' and r['record_id'] in getattr(self.store,'drafts',{})
                or status=='confirmed' and confirmed or status=='pending' and not confirmed or status=='ai' and bool(r.get('ai_revision')))

    def matches(self,r,opts):
        latest,review,conflict,value=self.state(r)
        confirmed=bool(review and review['action']=='confirm')
        if opts['exclude_blank']=='1' and opts['filter']!='drafts' and BLANK_VALUE.fullmatch(value):
            return False
        return self.in_scope(r,opts,value,review) and self.matches_status(r,opts['filter'],latest,conflict,value,confirmed)

    def word_summary(self, key, rows, opts):
        total=confirmed=filtered=0
        pending=[]
        item=None
        nonempty=remaining=0
        for r in rows:
            latest,review,conflict,value=self.state(r)
            done=bool(review and review['action']=='confirm')
            blank=bool(BLANK_VALUE.fullmatch(value))
            if not blank and r.get('dialect_id') and r.get('dialect_association_status')!='not_asserted_source_position_only':
                nonempty+=1
                remaining+=not done
            if not self.in_scope(r,opts,value,review):continue
            if blank and opts['exclude_blank']=='1':
                if opts['filter']!='drafts':continue
            else:
                total+=1
                confirmed+=done
            if not self.matches_status(r,opts['filter'],latest,conflict,value,done):continue
            filtered+=1
            if item is None:
                item=dict(book_entry_id=key,headword_raw=r['headword_raw'],pdf_page=r['pdf_page'],
                          printed_page=r.get('printed_page'),cells=0,confirmed=0,
                          first_record_id=r['record_id'],first_pending_record_id=None)
            item['cells']+=1
            item['confirmed']+=done
            if not done:
                pending.append(r)
                if item['first_pending_record_id'] is None:item['first_pending_record_id']=r['record_id']
        if item is not None:
            item.update(nonempty=nonempty,remaining=remaining)
        return item,total,confirmed,filtered,tuple(pending)

    def browse(self,query):
        opts=self.options(query);limit=int(query.get('limit',['100'])[0]);offset=int(query.get('offset',['0'])[0])
        if not 1<=limit<=200 or offset<0:raise ValueError('索引分页范围无效')
        jump=query.get('jump_page',[None])[0]
        if jump is not None:
            if not re.fullmatch(r'[0-9]{1,6}',jump) or str(int(jump)) not in self.printed_pages:
                raise ValueError('请输入有词目的正文页码')
            jump=str(int(jump))
        groups={};total=confirmed=filtered=0;pending=[]
        navigation = getattr(self.store, 'navigation', None)
        summaries = navigation.summaries(self, opts) if navigation else None
        after=query.get('after',[''])[0]
        for key,rows in self.words.items():
            item, n, done, count, waiting = summaries[key] if summaries is not None else self.word_summary(key, rows, opts)
            total += n
            confirmed += done
            filtered += count
            if item is not None:
                groups[key] = item
            if after and waiting:
                pending.append(waiting)
        words=list(groups.values());anchor=query.get('word',[''])[0];selected=None
        next_pending=None
        if jump:
            selected=next((i for i,w in enumerate(words) if str(w['printed_page'])==jump),None)
        elif after:
            if after not in self.positions:raise ValueError('下一条定位来源格不存在')
            position = self.positions[after]
            if query.get('pending_from_page', ['0'])[0] == '1':
                page = self.records[position]['pdf_page']
                next_pending = min((r for batch in pending for r in batch if r['pdf_page'] >= page),
                                   key=lambda r: r['pdf_page'], default=None)
            else:
                next_pending=next((r for batch in pending if self.positions[batch[-1]['record_id']] > position
                                   for r in batch if self.positions[r['record_id']] > position), None)
            if next_pending:selected=next(i for i,w in enumerate(words) if w['book_entry_id']==next_pending['book_entry_id'])
        elif query.get('locate',[''])[0]=='pending':
            selected=next((i for i,w in enumerate(words) if w['first_pending_record_id']),None)
        elif anchor in groups:
            selected=next(i for i,w in enumerate(words) if w['book_entry_id']==anchor)
            move=query.get('navigate',[''])[0]
            if move in ('next','previous'):selected=max(0,min(len(words)-1,selected+(1 if move=='next' else -1)))
        if selected is None and words and not jump and not after and query.get('locate',[''])[0]!='pending':selected=min(offset,len(words)-1)
        if selected is not None:offset=(selected//limit)*limit
        elif after and words:offset=min(offset, ((len(words)-1)//limit)*limit)
        selection=None
        if selected is not None:
            w=words[selected];rid=next_pending['record_id'] if next_pending else w['first_pending_record_id'] if query.get('locate',[''])[0]=='pending' else None
            selection=dict(book_entry_id=w['book_entry_id'],record_id=rid or w['first_record_id'],word_index=selected)
        visible_words=words[offset:offset+limit]
        return dict(words=visible_words,offset=offset,limit=limit,word_count=len(words),cell_count=filtered,
                    progress=dict(confirmed=confirmed,total=total),selection=selection,
                    revision=len(self.store.events))

    def word(self,query):
        key=query.get('word',[''])[0]
        if key not in self.words:raise KeyError('词目不存在')
        opts=self.options(query);rows=[r for r in self.words[key] if self.matches(r,opts)]
        result=[];reviews={}
        for r in rows:
            if self.read_record is not None:
                r = self.read_record(r['record_id'])
            small={k:r[k] for k in self.CELL_FIELDS if k in r}
            small['postprocessed_value'] = current_reading(r, None)
            small['issues']=[dict(code=i.get('code'),message=i.get('message') or i.get('note','')) for i in r.get('issues',[])]
            warnings=r.get('postprocessing',{}).get('warnings',[])
            if warnings:small['postprocessing']={'warnings':[{k:w[k] for k in ('code','message') if k in w} for w in warnings]}
            result.append(small)
            latest=self.store.latest.get(r['record_id'])
            if latest:reviews[r['record_id']]={k:latest[k] for k in self.REVIEW_FIELDS if k in latest}
        response = dict(records=result,reviews=reviews,revision=len(self.store.events))
        if hasattr(self.store, 'drafts'):
            response['drafts'] = {r['record_id']: self.store.drafts[r['record_id']] for r in rows
                                  if r['record_id'] in self.store.drafts}
        return response


class ProofHTTPServer(ThreadingHTTPServer):
    # Windows SO_REUSEADDR can allow a second listener to steal requests.
    allow_reuse_address = os.name != 'nt'

    def server_bind(self):
        if hasattr(socket, 'SO_EXCLUSIVEADDRUSE'):
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


def current_reading(record, review):
    value = review['value'] if review else record.get('postprocessed_value', record['base_value'])
    return normalize_current_reading(value)


def export_fields(record, latest):
    conflict = bool(latest and latest['base_fingerprint'] != record['base_fingerprint'])
    current = None if conflict else latest
    value = current_reading(record, current)
    return dict(current_review=current, stale_review=latest if conflict else None,
                source_conflict=conflict, manual_uncertainty='/?' in value, current_value=value)


def excel_text(value):
    if isinstance(value, str) and value.lstrip().startswith(('=', '+', '-', '@')):
        return "'" + value
    return value


def export_wide_csv(output, records, latest_by_record):
    dialects = {}
    words = {}
    for record in records:
        word_id = record['book_entry_id']
        _, readings = words.setdefault(word_id, (record['headword_raw'], {}))
        if record.get('record_type', 'dialect_reading') != 'dialect_reading':
            continue
        dialect_id = record['dialect_id']
        dialects.setdefault(dialect_id, record.get('dialect_name') or dialect_id)
        if dialect_id in readings:
            raise ValueError(f'词目 {word_id} 的调查点 {dialect_id} 有多格读音。')
        fields = export_fields(record, latest_by_record.get(record['record_id']))
        readings[dialect_id] = fields['current_value']

    order = sorted(dialects, key=int)
    writer = csv.writer(output)
    writer.writerow(['编号', '词义', *(dialects[key] for key in order)])
    for word_id, (headword, readings) in words.items():
        writer.writerow(map(excel_text, (word_id, headword, *(readings.get(key, '') for key in order))))


def export_csv(output, records, latest_by_record, confirmed, collaboration):
    writer = csv.writer(output)
    columns = ['record_id', '编号', '词目', '语言点', 'PDF页', '印刷页', '来源原值', '当前读音', '保存方式',
               '文字状态', '附标状态', '调值状态', '校对者', '备注', 'revision', 'base_fingerprint',
               'source_conflict', 'stale_review_value', 'stale_revision', '记录类型', '来源行', '调查点关联状态', '人工存疑']
    writer.writerow(columns + (['校对账号'] if collaboration else []) + ['汉借词'])
    for record in records:
        fields = export_fields(record, latest_by_record.get(record['record_id']))
        review = fields['current_review'] or {}
        if confirmed and review.get('action') != 'confirm':
            continue
        stale = fields['stale_review'] or {}
        row = [record['record_id'], record['book_entry_id'], record['headword_raw'],
               record.get('dialect_name', record['dialect_id']), record['pdf_page'], record['printed_page'],
               record['base_value'], fields['current_value'], review.get('action', ''),
               *[review.get(key, record.get(key, 'unreviewed')) for key in ('text_status', 'diacritic_status', 'tone_status')],
               review.get('reviewer', ''), review.get('note', ''), review.get('revision', ''), record['base_fingerprint'],
               fields['source_conflict'], stale.get('value', ''), stale.get('revision', ''), record.get('record_type', 'dialect_reading'),
               record.get('source_row_number', ''), record.get('dialect_association_status', ''), fields['manual_uncertainty']]
        if collaboration:
            writer.writerow([*map(excel_text, row), review.get('author_id', ''), review.get('chinese_loanword', False)])
        else:
            writer.writerow([*row, review.get('chinese_loanword', False)])


class CorpusSnapshot:
    """Keep the search index in memory and pin full records to this corpus version."""

    INDEX_FIELDS = (
        'record_id', 'book_entry_id', 'headword_raw', 'dialect_id', 'dialect_name',
        'pdf_page', 'printed_page', 'base_provenance', 'base_fingerprint', 'base_value',
        'postprocessed_value', 'record_type', 'source_row_number', 'dialect_association_status',
        'text_status', 'diacritic_status', 'tone_status',
    )

    def __init__(self, corpus_path, ai_path):
        self.records = []
        self.offsets = {}
        self.lock = threading.Lock()
        self.file = tempfile.TemporaryFile(mode='w+b')
        self.close = weakref.finalize(self, self.file.close)
        try:
            self.load(corpus_path, ai_path)
        except BaseException:
            self.close()
            raise

    def load(self, corpus_path, ai_path):
        try:
            ai_source = ai_path.read_bytes()
        except FileNotFoundError:
            ai_source = b''
        ai_text = ai_source.decode('utf-8')
        ai_ids = {json.loads(line)['record_id'] for line in ai_text.splitlines() if line.strip()}
        pending = {}
        digest = hashlib.sha256()
        with corpus_path.open('rb') as source:
            for line in source:
                digest.update(line)
                if not line.strip():
                    continue
                record = json.loads(line)
                rid = record['record_id']
                if rid in ai_ids:
                    pending[rid] = (len(self.records), record)
                else:
                    self.write_record(rid, line)
                self.records.append(self.index_record(record))
        self.version = hashlib.sha256(digest.digest() + hashlib.sha256(ai_source).digest()).hexdigest()
        self.ai_revision_count = 0
        if ai_text:
            apply_ai_revisions = runpy.run_path(str(ROOT / 'scripts/proof_ai_revisions.py'))['apply_ai_revisions']
            self.ai_revision_count = apply_ai_revisions((r for _, r in pending.values()), ai_text)
            for rid, (position, record) in pending.items():
                self.write_record(rid, json.dumps(record, ensure_ascii=False).encode('utf-8') + b'\n')
                self.records[position] = self.index_record(record)
        self.file.flush()

    @classmethod
    def index_record(cls, record):
        summary = {key: record[key] for key in cls.INDEX_FIELDS if key in record}
        summary.update(issues=bool(record.get('issues')), ai_revision=bool(record.get('ai_revision')))
        return summary

    def write_record(self, rid, line):
        self.offsets[rid] = (self.file.tell(), len(line))
        self.file.write(line)

    def read_record(self, rid):
        offset, length = self.offsets[rid]
        with self.lock:
            self.file.seek(offset)
            raw = self.file.read(length)
        return json.loads(raw)

    def full_records(self):
        for summary in self.records:
            yield self.read_record(summary['record_id'])


def make_handler(root, reviews=None, *, database_path=None, base_path='', public_origin=None, handoff=None):
    database = None
    if database_path is not None:
        if reviews is not None:
            raise ValueError('--reviews 与协作数据库模式不能同时使用。')
        origin = urlsplit(public_origin or '')
        if (origin.scheme != 'https' or not origin.hostname or origin.username is not None or
                origin.path or origin.query or origin.fragment or public_origin != 'https://' + origin.netloc):
            raise ValueError('协作模式须指定 HTTPS 站点来源，例如 https://enatsu.top（不带路径）。')
        if not re.fullmatch(r'(?:/[a-zA-Z0-9][a-zA-Z0-9_-]*)+', base_path):
            raise ValueError('协作模式须指定子路径，例如 /ipa-ocr-proof（末尾不加斜线）。')
        accounts = runpy.run_path(str(ROOT / 'scripts/proof_accounts.py'))
        database = accounts['Database'](database_path)
        members = runpy.run_path(str(ROOT / 'scripts/proof_members.py'))
        registration_times = []
        registration_lock = threading.Lock()
    elif base_path or public_origin:
        raise ValueError('子路径和公开 HTTPS 来源须与协作数据库一起启用。')
    login_slots = threading.BoundedSemaphore(2)
    browse_slots = threading.BoundedSemaphore(2)
    export_slot = threading.BoundedSemaphore(1)
    corpus_path = root / 'data/proof/corpus.jsonl'
    ai_path = corpus_path.with_name('ai-revisions.jsonl')
    if cache_directory := os.environ.get('IPA_PROOF_SNAPSHOT_CACHE'):
        from proof_snapshot_cache import open_snapshot
        corpus = open_snapshot(corpus_path, ai_path, cache_directory, CorpusSnapshot,
                               handoff['key'] if handoff else None)
    else:
        corpus = CorpusSnapshot(corpus_path, ai_path)
    records = corpus.records
    corpus_version = corpus.version
    ai_revision_count = corpus.ai_revision_count
    manifest_path = root / 'data/proof/manifest.json'
    manifest = (handoff['manifest'] if handoff else
                json.loads(manifest_path.read_text(encoding='utf-8')) if manifest_path.exists() else {})
    if manifest.get('records', len(records)) != len(records):
        raise ValueError('语料与清单格数不一致')
    legacy_path = root / 'data/proof/reviews.jsonl'
    writable = database is not None or (reviews is not None and Path(reviews).resolve() != legacy_path.resolve())
    store = (CollaborationStore(records, database, corpus_version, corpus.read_record) if database else
             ReviewStore(records, reviews or legacy_path, corpus.read_record))
    catalog=Catalog(records,store,corpus.read_record)
    pages=sorted({(r['pdf_page'],r.get('printed_page')) for r in records})
    presence = Presence(store.records) if database else None

    @lru_cache(maxsize=1)
    def frontend_digest(stamps):
        return code_digest(root / 'proof', FRONTEND_FILES)

    class Handler(BaseHTTPRequestHandler):
        timeout = 30

        @staticmethod
        def warm_navigation():
            if not database or not database.mysql:
                return
            try:
                with database.connect() as connection:
                    if navigation_generation(connection) is None:
                        return
                    view = store.browse_view(connection, '', {})
                scoped = copy.copy(catalog)
                scoped.store = view
                for status in ('all', 'pending', 'confirmed'):
                    scoped.browse({'filter': [status]})
            except Exception:
                # Warmup is optional. Normal requests retry from their own transaction.
                traceback.print_exc()

        def log_message(self, *args):
            pass

        def start_response(self, code, kind, length, filename=None, headers=(), cache_control="no-store"):
            self.send_response(code)
            self.send_header('Content-Type', kind)
            if length is not None:
                self.send_header('Content-Length', str(length))
            self.send_header('Cache-Control', cache_control)
            self.send_header('X-Content-Type-Options', 'nosniff')
            if database:
                self.send_header('Content-Security-Policy',
                                 "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; "
                                 "object-src 'none'; frame-ancestors 'none'; form-action 'self'; base-uri 'self'")
                self.send_header('Referrer-Policy', 'same-origin')
            if filename:
                self.send_header('Content-Disposition', f'attachment; filename="{filename}"')
            for key, value in headers:
                self.send_header(key, value)
            self.end_headers()

        def respond(self, code, content, kind='application/json; charset=utf-8', filename=None, headers=()):
            if not isinstance(content, bytes):
                content = json.dumps(content, ensure_ascii=False,separators=(',',':')).encode('utf-8')
            self.start_response(code, kind, len(content), filename, headers)
            try:self.wfile.write(content)
            except (BrokenPipeError,ConnectionResetError):pass  # canceled navigation/search

        def redirect(self, path):
            return self.respond(303, b'', headers=(('Location', base_path + path),))

        def route(self):
            parsed = urlsplit(self.path)
            if base_path and not parsed.path.startswith(base_path + '/'):
                return None
            return parsed._replace(path=parsed.path[len(base_path):])

        def session_token(self):
            cookie = SimpleCookie()
            try:
                cookie.load(self.headers.get('Cookie', ''))
            except CookieError:
                return None
            return cookie[SESSION_COOKIE].value if SESSION_COOKIE in cookie else None

        def login_page(self, code=200, message='', username=''):
            prefix = html.escape(base_path, quote=True)
            account = html.escape(username[:64], quote=True)
            error = f'<p class="login-error" role="alert">{html.escape(message)}</p>' if message else ''
            page = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>登录 · 彝语原图校对台</title>
<script src="{prefix}/theme.js"></script><link rel="stylesheet" href="{prefix}/theme.css"><link rel="stylesheet" href="{prefix}/login.css">
</head>
<body>
<main class="login-panel">
  <div class="login-intro">
    <p class="book-title">云南彝语方言词语汇编</p>
    <h1>原图校对台</h1>
  </div>
  <section class="login-content" aria-labelledby="login-title">
    <label class="theme-picker">外观 <select id="theme-mode"><option value="auto">跟随系统</option><option value="light">浅色</option><option value="dark">深色</option></select></label><h2 id="login-title">登录</h2>
    {error}
    <form action="{prefix}/login" method="post">
      <label for="username">账号</label>
      <input id="username" name="username" value="{account}" autocomplete="username" autocapitalize="none" spellcheck="false" required maxlength="64">
      <label for="password">密码</label>
      <input id="password" type="password" name="password" autocomplete="current-password" required maxlength="256">
      <button type="submit">登录</button>
    </form>
    <a href="{prefix}/register">申请注册</a>
  </section>
</main>
</body>
</html>"""
            return self.respond(code, page.encode('utf-8'), 'text/html; charset=utf-8')

        def member_page(self, path, message='', code=200):
            page = members['render'](path,base_path,database,self.session_token(),message)
            return self.respond(code,page.encode('utf-8'),'text/html; charset=utf-8')

        def membership(self, path):
            if self.headers.get_content_type() != 'application/x-www-form-urlencoded':
                return self.respond(415, {'error':'请使用账户表单。'})
            if path == '/register':
                with registration_lock:
                    now = time.monotonic()
                    registration_times[:] = [t for t in registration_times if now-t < 60]
                    if len(registration_times) >= 20:
                        return self.member_page(path,'申请过于频繁，请稍后再试。',429)
                    registration_times.append(now)
            else:
                with database.connect() as c:
                    actor = database.session_user(c,self.session_token())
                    if not actor:
                        return self.redirect('/login')
                    if path == '/admin':
                        members['admin'](c,actor['id'])
            if not login_slots.acquire(blocking=False):
                return self.member_page(path,'服务繁忙，请稍后再试。',429)
            try:
                pairs=parse_qs(self.read_body(8192),keep_blank_values=True,max_num_fields=8)
                if any(len(values)!=1 for values in pairs.values()):
                    raise ValueError('表单字段重复。')
                fields={key:values[0] for key,values in pairs.items()}
                members['change'](database,path,fields,self.session_token(),accounts['password_hash'])
            except members['AccessDenied']:
                raise
            except ValueError as error:
                return self.member_page(path,str(error),400)
            finally:
                login_slots.release()
            if path == '/register':
                return self.redirect('/login?registered=1')
            if path == '/profile' and fields.get('password'):
                return self.respond(303,b'',headers=(('Location',base_path+'/login?changed=1'),self.cookie('',0)))
            return self.redirect(path+'?saved=1')

        def cookie(self, token, max_age):
            return ('Set-Cookie', f'{SESSION_COOKIE}={token}; Path={base_path}/; Max-Age={max_age}; '
                    'Secure; HttpOnly; SameSite=Strict')

        def do_GET(self):
            if database and urlsplit(self.path).path == base_path:
                return self.redirect('/')
            parsed = self.route()
            if parsed is None:
                return self.respond(404, {'error': '未找到'})
            user = None
            if parsed.path == f'/proof/{IPA_WEBFONT}':
                return self.get_route(parsed, user)
            if database:
                if parsed.path in ('/login.css', '/theme.css', '/theme.js', '/contributions.js'):
                    try:
                        asset = (root / 'proof' / parsed.path[1:]).read_bytes()
                    except OSError:
                        return self.respond(404, {'error': '未找到'})
                    mime = 'text/javascript' if parsed.path.endswith('.js') else 'text/css'
                    return self.respond(200, asset, mime + '; charset=utf-8')
                try:
                    with database.connect() as connection:
                        user = database.session_user(connection, self.session_token())
                except sqlite3.OperationalError:
                    return self.respond(503, {'error': '协作数据库暂不可用，请稍后再试。'})
                if parsed.path == '/login':
                    return self.redirect('/') if user else self.login_page(message={'registered=1':'申请已提交，请等待管理员审批。','changed=1':'密码已更新，请重新登录。'}.get(parsed.query,''))
                if parsed.path in ('/register','/profile','/admin','/contributions'):
                    if parsed.path != '/register' and not user:
                        return self.redirect('/login')
                    try:
                        return self.member_page(parsed.path,'已保存。' if parsed.query=='saved=1' else '')
                    except members['AccessDenied'] as error:
                        return self.respond(403,{'error':str(error)})
                    except sqlite3.DatabaseError:
                        return self.respond(503,{'error':'账户服务暂不可用。'})
                if user is None:
                    if parsed.path in ('/', '/proof/', '/proof/index.html'):
                        return self.redirect('/login')
                    return self.respond(401, {'error': '请先登录。'})
            try:
                return self.get_route(parsed, user)
            except sqlite3.OperationalError:
                return self.respond(503, {'error': '协作数据库暂不可用，请稍后再试。'})

        def get_route(self, parsed, user):
            if database and parsed.path == '/api/membership':
                with database.connect() as c:
                    actor = database.session_user(c,self.session_token())
                    if not actor:
                        return self.respond(401,{'error':'请重新登录。'})
                    is_admin = members['identity'](c,actor['id'])['level']=='admin'
                    return self.respond(200,dict(admin=is_admin,pending=members['pending_count'](c) if is_admin else 0))
            if parsed.path == '/api/code-version':
                return self.respond(200, {'version': self.code_version()})
            if parsed.path in ('/api/bootstrap','/api/words','/api/word','/api/cell'):
                query=parse_qs(parsed.query,keep_blank_values=True)
                try:
                    if parsed.path == '/api/bootstrap':
                        data = dict(api_version=2, records=len(records), words=len(catalog.words),
                                    writable=writable, corpus_version=corpus_version,
                                    pages=[dict(pdf_page=p, printed_page=n) for p, n in pages], index_page_size=100,
                                    dialects=catalog.dialects)
                        if user:
                            data['user'] = dict(user)
                            with database.connect() as connection:
                                data['reviewers'] = catalog.reviewer_options(store.navigation_snapshot(connection).latest)
                        else:
                            with store.lock:
                                data['reviewers'] = catalog.reviewer_options(store.latest)
                    elif user:
                        rid = query.get('record_id', [''])[0] if parsed.path == '/api/cell' else None
                        word_ids = None
                        if parsed.path == '/api/word':
                            word = query.get('word', [''])[0]
                            if word not in catalog.words:
                                raise KeyError('词目不存在')
                            word_ids = [r['record_id'] for r in catalog.words[word]]
                        browsing = parsed.path == '/api/words'
                        with browse_slots if browsing else nullcontext():
                            with database.connect() as connection:
                                if browsing:
                                    view = store.browse_view(connection, user['id'], query)
                                else:
                                    view = store.view(connection, user['id'], record_id=rid, word_ids=word_ids)
                                if parsed.path in ('/api/words', '/api/word'):
                                    shared_version = self.shared_version(connection)
                            data = self.catalog_data(parsed.path, query, view)
                            if browsing:
                                del view
                                # Save one round trip on navigation. A concurrent confirmation
                                # invalidates the combined response; use the normal word fetch.
                                if query.get('include_word') == ['1'] and data['selection']:
                                    key = data['selection']['book_entry_id']
                                    ids = [r['record_id'] for r in catalog.words[key]]
                                    with database.connect() as connection:
                                        if self.shared_version(connection) == shared_version:
                                            detail = store.view(connection, user['id'], word_ids=ids)
                                            data['selected_word'] = self.catalog_data(
                                                '/api/word', dict(query, word=[key]), detail)
                                            data['selected_word']['shared_version'] = shared_version
                        if parsed.path in ('/api/words', '/api/word'):
                            data['shared_version'] = shared_version
                        if parsed.path == '/api/word':
                            pinned = query.get('pinned',[''])[0]
                            if pinned in word_ids:
                                data['pinned_review'] = view.latest.get(pinned)
                                data['pinned_draft'] = view.drafts.get(pinned)
                    else:
                        with store.lock:
                            data = self.catalog_data(parsed.path, query, store)
                    return self.respond(200,data)
                except (ValueError,TypeError) as error:return self.respond(400,{'error':str(error)})
                except KeyError as error:return self.respond(404,{'error':str(error)})
            if parsed.path == '/api/server-info':
                return self.respond(200, {'pid': os.getpid(), 'confirmation_scope': 'whole_cell',
                                          'reviewer_required': bool(database), 'manual_uncertainty_marker': '/?',
                                          'confirmed_may_be_uncertain': True,
                                          'api_version':2,
                                          'ai_revision_count':ai_revision_count,
                                          'postprocessing_rules': manifest.get('postprocessing',{}).get('rule_ids',[])})
            if parsed.path in ('/api/corpus','/api/reviews','/proof/corpus.js'):
                return self.respond(410, {'error':'已改为按需加载，请刷新校对台；全量数据请使用导出。'})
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
                with (folder / sid / f'ocr.{fmt}').open('rb') as source:
                    kind = 'text/csv; charset=utf-8' if fmt == 'csv' else 'application/x-ndjson'
                    return self.download(source, kind, f'ocr-source.{fmt}')
            if parsed.path == '/api/export':
                fmt = parse_qs(parsed.query).get('format', ['csv'])[0]
                if fmt not in ('csv', 'wide', 'jsonl', 'history', 'confirmed', 'drafts') or fmt == 'drafts' and not user:
                    return self.respond(400, {'error': '未知导出格式'})
                if user:
                    snapshot = store.export_view(fmt, user['id'])
                else:
                    with store.lock:
                        snapshot = nullcontext(SimpleNamespace(latest=store.latest.copy(), events=tuple(store.events)))
                return self.export(fmt, snapshot)
            relative = unquote(parsed.path).lstrip('/') or 'proof/index.html'
            if relative == 'proof/':
                relative += 'index.html'
            parts = Path(relative).parts
            if not parts or parts[0] not in ('proof', 'derived') or any(p in ('..', '.') or p.startswith('.') for p in parts):
                return self.respond(404, {'error': '未找到'})
            if '\\' in relative or (parts[0] == 'proof' and
                                        (len(parts) != 2 or parts[1] not in FRONTEND_FILES)):
                return self.respond(404, {'error': '未找到'})
            target = root / relative
            try:
                allowed = root.resolve() / parts[0]
                if (not target.resolve().is_relative_to(allowed) or not target.is_file() or
                        database and parts[0] == 'derived' and target.suffix.lower()
                        not in ('.png', '.jpg', '.jpeg', '.webp', '.gif', '.bmp', '.tif', '.tiff')):
                    return self.respond(404, {'error': '未找到'})
                if parts[0] == 'derived' and target.suffix.lower() in ('.png','.jpg','.jpeg','.webp','.gif','.bmp','.tif','.tiff'):
                    return self.serve_image(target)
                raw = target.read_bytes()
            except (OSError, ValueError):
                return self.respond(404, {'error': '未找到'})
            if relative == 'proof/index.html':
                version = self.code_version()
                meta = f'<meta name="proof-code-version" content="{version}">'.encode()
                if database:
                    base = f'<base href="{base_path}/proof/"><meta name="proof-collaboration" content="1">'.encode()
                    raw = raw.replace(b'<head>', b'<head>' + base, 1)
                raw = raw.replace(b'</head>', meta + b'</head>', 1)
            mime = 'font/woff2' if target.name == IPA_WEBFONT else mimetypes.guess_type(str(target))[0]
            return self.respond(200, raw, mime or 'application/octet-stream')

        def serve_image(self, target):
            with target.open('rb') as source:
                info = os.fstat(source.fileno())
                tag = f'"{info.st_ino:x}-{info.st_size:x}-{info.st_mtime_ns:x}-{info.st_ctime_ns:x}"'
                headers = (('ETag', 'W/' + tag), ('Vary', 'Cookie'))
                validators = {item.strip().removeprefix('W/') for item in self.headers.get('If-None-Match','').split(',')}
                unchanged = tag in validators or '*' in validators
                self.start_response(304 if unchanged else 200, mimetypes.guess_type(target)[0] or 'application/octet-stream',
                                    None if unchanged else info.st_size, headers=headers, cache_control='private, no-cache')
                if not unchanged:
                    try:
                        shutil.copyfileobj(source, self.wfile, length=128*1024)
                    except (BrokenPipeError, ConnectionResetError, TimeoutError):
                        pass

        def code_version(self):
            stamps = tuple(file_stamp(root / 'proof' / name) for name in FRONTEND_FILES)
            return self.server.backend_version + ':' + frontend_digest(stamps)

        @staticmethod
        def shared_version(connection):
            generation = navigation_generation(connection)
            if generation is not None:
                return generation
            return connection.execute('SELECT COALESCE(MAX(seq),0) AS version FROM review_events WHERE shared=1').fetchone()['version']

        def catalog_data(self, path, query, snapshot):
            if path == '/api/cell':
                rid = query.get('record_id', [''])[0]
                if rid not in store.records:
                    raise KeyError('来源格不存在')
                events = snapshot.events if database else list(store.by_record.get(rid, []))
                return dict(record=corpus.read_record(rid), events=list(substantive_history(events)))
            scoped = copy.copy(catalog)
            scoped.store = snapshot
            if path == '/api/words':
                return scoped.browse(query)
            return dict(scoped.word(query), corpus_version=corpus_version)

        def download(self, raw, kind, name):
            self.start_response(200, kind, os.fstat(raw.fileno()).st_size, name)
            try:
                shutil.copyfileobj(raw, self.wfile, length=256 * 1024)
            except (BrokenPipeError, ConnectionResetError):
                pass

        def export(self, fmt, source):
            names = {'history': 'review-history.jsonl', 'drafts': 'proof-my-drafts.jsonl',
                     'jsonl': 'proof-current.jsonl', 'csv': 'proof-current.csv',
                     'confirmed': 'proof-confirmed.csv', 'wide': 'proof-current-by-dialect.csv'}
            csv_output = fmt in ('csv', 'wide', 'confirmed')
            kind = 'text/csv; charset=utf-8' if csv_output else 'application/x-ndjson'
            with tempfile.TemporaryFile(mode='w+b') as raw:
                with io.TextIOWrapper(raw, encoding='utf-8-sig' if csv_output else 'utf-8', newline='') as output:
                    with export_slot, source as snapshot:
                        if fmt in ('history', 'drafts'):
                            events = substantive_history(snapshot.events) if fmt == 'history' else snapshot.drafts
                            for event in events:
                                output.write(json.dumps(event, ensure_ascii=False) + '\n')
                        elif fmt == 'wide':
                            export_wide_csv(output, records, snapshot.latest)
                        elif csv_output:
                            export_csv(output, records, snapshot.latest, fmt == 'confirmed', bool(database))
                        else:
                            for record in corpus.full_records():
                                fields = export_fields(record, snapshot.latest.get(record['record_id']))
                                output.write(json.dumps(dict(record, **fields), ensure_ascii=False) + '\n')
                        output.flush()
                    raw.seek(0)
                    return self.download(raw, kind, names[fmt])

        def read_body(self, max_bytes=100000):
            length = int(self.headers.get('Content-Length', '0'))
            if not 0 < length <= max_bytes:
                raise ValueError('请求过大或为空')
            return self.rfile.read(length).decode('utf-8')

        def login(self):
            if self.headers.get_content_type() != 'application/x-www-form-urlencoded':
                return self.login_page(415, '请通过登录页提交。')
            username = ''
            try:
                fields = parse_qs(self.read_body(8192), max_num_fields=2)
                username = fields.get('username', [''])[0].strip()
                if not login_slots.acquire(blocking=False):
                    return self.login_page(429, '登录请求较多，请稍后重试。', username)
                try:
                    token = database.login(username, fields.get('password', [''])[0])
                finally:
                    login_slots.release()
            except ValueError:
                token = None
            if not token:
                return self.login_page(401, '账号或密码无效。', username)
            database.logout(self.session_token())
            return self.respond(303, b'', headers=(('Location', base_path + '/'),
                                                  self.cookie(token, database.session_seconds)))

        def do_POST(self):
            parsed = self.route()
            if not parsed or parsed.path not in (('/api/reviews', '/api/input-check', '/api/presence', '/login', '/logout', '/register', '/admin', '/profile') if database else ('/api/reviews', '/api/input-check')):
                return self.respond(404, {'error': '未找到'})
            origin = self.headers.get('Origin')
            if database and origin != public_origin or not database and origin and origin != f'http://{self.headers.get("Host")}':
                return self.respond(403, {'error': '仅允许本页保存'})
            try:
                if parsed.path == '/login':
                    return self.login()
                if parsed.path in ('/register','/profile','/admin'):
                    try:
                        return self.membership(parsed.path)
                    except members['AccessDenied'] as error:
                        return self.respond(403,{'error':str(error)})
                    except sqlite3.DatabaseError:
                        return self.respond(503,{'error':'账户服务暂不可用。'})
                if parsed.path == '/logout':
                    database.logout(self.session_token())
                    return self.respond(303, b'', headers=(('Location', base_path + '/login'), self.cookie('', 0)))
                if database:
                    if self.headers.get_content_type() != 'application/json':
                        return self.respond(415, {'error': '仅支持 JSON 请求。'})
                    token = self.session_token()
                    with database.connect() as connection:
                        user = database.session_user(connection, token)
                        if user and parsed.path == '/api/presence':
                            shared_version = self.shared_version(connection)
                    if user is None:
                        raise Unauthorized
                    if parsed.path == '/api/presence':
                        return self.respond(200, dict(presence.update(user, json.loads(self.read_body(2048))), shared_version=shared_version, code_version=self.code_version()))
                if parsed.path == '/api/input-check':
                    data = json.loads(self.read_body())
                    record = store.records.get(data.get('record_id'))
                    if not record:
                        return self.respond(404, {'error': '来源格不存在'})
                    if record.get('dialect_association_status') == 'not_asserted_source_position_only':
                        return self.respond(200, {'issues': []})
                    return self.respond(200, input_diagnostics(data.get('value'), record.get('dialect_id')))
                if database:
                    event = store.save(json.loads(self.read_body()), token)
                else:
                    if not writable:
                        return self.respond(403, {'error': '本地历史日志为只读，正式校对请连接远程服务。'})
                    event = store.save(json.loads(self.read_body()))
                return self.respond(200 if event.get('unchanged') else 201, event)
            except Unauthorized:
                return self.respond(401, {'error': '登录已失效，请重新登录。'})
            except Conflict as error:
                return self.respond(409, {'error': str(error)})
            except Reloading:
                return self.respond(503, {'error': '校对服务已重载，草稿已保留，请重试保存。'})
            except sqlite3.OperationalError:
                return self.respond(503, {'error': '协作数据库暂不可用，请稍后再试。'})
            except (ValueError, TypeError, AttributeError) as error:
                return self.respond(400, {'error': str(error)})

    return Handler, store


def make_server(root=ROOT, port=8765, reviews=None, auto_port=False, *, database_path=None,
                base_path='', public_origin=None):
    if not 0 <= port <= 65535:
        raise ValueError('端口须在0至65535之间')
    root = Path(root).absolute()
    options = dict(database_path=database_path, base_path=base_path, public_origin=public_origin)
    if database_path is not None and not str(database_path).startswith('mysql:'):
        database_file = Path(database_path).resolve()
        if any(database_file.is_relative_to(root.resolve() / folder) for folder in ('proof', 'derived')):
            raise ValueError('协作数据库必须放在网页和图片目录以外。')
    backend, paths = watched_files(root)
    def stamps():
        return tuple(file_stamp(path) for path in paths)
    saved = os.environ.pop('IPA_PROOF_RELOAD_HANDOFF', None)
    handoff = json.loads(saved) if saved else None
    initial = stamps()
    if handoff:
        initial = tuple(tuple(value) if value else None for value in handoff['stamps'])
    while True:
        try:
            handler, store = make_handler(root, reviews, **options, handoff=handoff)
            break
        except (ValueError, OSError, subprocess.CalledProcessError):
            current = stamps()
            if handoff or current == initial:
                raise
            initial = current
    candidate = port
    while True:
        try:
            server = ProofHTTPServer(('127.0.0.1', candidate), handler)
            break
        except OSError as error:
            occupied = error.errno in (errno.EADDRINUSE, errno.EACCES) or getattr(error, 'winerror', None) in (10048, 10013)
            if not auto_port or not occupied or candidate == 0 or candidate >= 65535:
                raise
            print(f'端口 {candidate} 已占用或不可用，尝试 {candidate + 1}…', flush=True)
            candidate += 1
    server.restart_requested = False
    server.loaded_stamps = initial
    if database_path is not None:
        # server_close waits for accepted requests (including saves) before exec.
        server.daemon_threads = False
    server.review_store = store
    server.collaboration_options = options
    server.backend_version = uuid.uuid4().hex
    return server


def watched_files(root):
    from proof_snapshot_cache import builder_inputs
    backend = (*builder_inputs(root), *(root / 'scripts' / name for name in
                ('proof_accounts.py', 'proof_mysql.py', 'proof_members.py')))
    data = root / 'data/proof'
    return backend, (*backend, data / 'manifest.json', data / 'corpus.jsonl',
                     data / 'ai-revisions.jsonl', root / 'data/ocr/snapshots/current.json')


def enable_live_reload(server, root=ROOT, reviews=None):
    root = Path(root).absolute()
    script = root / 'scripts/serve_proof.py'
    manifest = root / 'data/proof/manifest.json'
    options = server.collaboration_options
    collaborative = options['database_path'] is not None
    if not collaborative and reviews is None:
        reviews = server.review_store.path
    backend_files, paths = watched_files(root)

    def runtime_stamps():
        return tuple(file_stamp(path) for path in paths)

    def source_stamps():
        return {} if collaborative else build_input_stamps(root)

    built_inputs = source_stamps()
    observed = (built_inputs, runtime_stamps())
    attempted = (built_inputs, server.loaded_stamps)
    retry_at = 0
    manifest_stamp = file_stamp(manifest)
    if manifest_stamp and any(stamp and stamp[0] > manifest_stamp[0] for stamp in built_inputs.values()):
        # Source edits made while the server was stopped also need a build.
        built_inputs = None
        attempted = None
    next_check = time.monotonic()
    worker = None
    failed_review = None

    def reload_backend(inputs, runtime):
        nonlocal built_inputs, observed, attempted
        try:
            if inputs != built_inputs:
                subprocess.run([sys.executable, '-X', 'utf8', str(script.with_name('build_proof_corpus.py'))],
                               cwd=root, check=True, stdout=subprocess.DEVNULL)
                if source_stamps() != inputs:
                    return  # Let the next stable set of inputs trigger another build.
                built_inputs = inputs
                after_build = runtime_stamps()
                if after_build[:len(backend_files)] != runtime[:len(backend_files)]:
                    return  # Recheck serving code that changed while the corpus was building.
                runtime = after_build
            build = runpy.run_path(str(script))['make_handler']
            handler, store = build(root, reviews, **options)
            if runtime_stamps() != runtime:
                return
            old_store = server.review_store
            # Keep serving the old snapshot while building. Include saves made during the build.
            with old_store.lock:
                if not collaborative:
                    store.reload_reviews()
                old_store.retired = True
                server.RequestHandlerClass = handler
                server.review_store = store
                server.backend_version = uuid.uuid4().hex
            attempted = observed = (inputs, runtime)
            server.loaded_stamps = runtime
            print(f'校对服务已更新（端口 {server.server_port}）', flush=True)
        except Exception:
            print('校对服务更新失败，继续使用上一版，等待下一次文件变动。', flush=True)
            traceback.print_exc()
            if collaborative:
                raise

    def check_updates():
        nonlocal attempted, observed, failed_review, retry_at
        try:
            current = source_stamps(), runtime_stamps()
            if current != observed:
                observed = current
                retry_at = 0
            elif current != attempted or (retry_at and time.monotonic() >= retry_at):
                attempted = current
                retry_at = 0
                cache = os.environ.get('IPA_PROOF_SNAPSHOT_CACHE')
                code_changed = current[1][:len(backend_files)] != server.loaded_stamps[:len(backend_files)]
                if collaborative and (not cache or code_changed):
                    if cache:
                        result = subprocess.check_output([
                            sys.executable, '-X', 'utf8', str(script.with_name('proof_snapshot_cache.py')),
                            '--prepare', str(manifest.with_name('corpus.jsonl')),
                            str(manifest.with_name('ai-revisions.jsonl')), cache])
                        handoff = json.loads(result)
                        if runtime_stamps() != current[1]:
                            return
                        handoff['stamps'] = current[1]
                        os.environ['IPA_PROOF_RELOAD_HANDOFF'] = json.dumps(handoff, ensure_ascii=False)
                    server.restart_requested = True
                    server.shutdown()
                else:
                    reload_backend(*current)
                return
        except Exception:
            retry_at = time.monotonic() + 30
            print('候选版本未启用，当前服务继续运行，30 秒后重试。', flush=True)
            traceback.print_exc()
            return
        if collaborative:
            return
        store = server.review_store
        stamp = None
        try:
            stamp = file_stamp(store.path)
            if store.external_review_update or (stamp != store.review_stamp and
                                                (store, stamp) != failed_review):
                with store.lock:
                    if store.reload_reviews() or store.external_review_update:
                        server.backend_version = uuid.uuid4().hex
                    store.external_review_update = False
                failed_review = None
        except OSError:
            return
        except Exception:
            failed_review = (store, stamp)
            print('人工修订日志更新失败，继续使用上一版。', flush=True)
            traceback.print_exc()

    def schedule_check():
        nonlocal next_check, worker
        now = time.monotonic()
        if now >= next_check and (worker is None or not worker.is_alive()):
            next_check = now + 1
            worker = threading.Thread(target=check_updates, daemon=True)
            worker.start()

    server.service_actions = schedule_check


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8765)
    parser.add_argument('--reviews', type=Path, help='独立的本地测试日志，默认只读历史日志')
    parser.add_argument('--database', help='已有的 SQLite 文件路径或 mysql:库名')
    parser.add_argument('--base-path', help='协作模式子路径，默认 /ipa-ocr-proof')
    parser.add_argument('--public-origin', help='协作模式公开 HTTPS 来源，如 https://enatsu.top')
    parser.add_argument('--open-browser', action='store_true', help='服务就绪后打开本机校对网页')
    args = parser.parse_args()
    base_path = args.base_path if args.base_path is not None else '/ipa-ocr-proof' if args.database else ''
    try:
        server = make_server(port=args.port, reviews=args.reviews, auto_port=not args.database,
                             database_path=args.database, base_path=base_path, public_origin=args.public_origin)
    except (OSError, ValueError, sqlite3.Error) as error:
        parser.exit(1, f'{error}\n')
    enable_live_reload(server, reviews=args.reviews)
    threading.Thread(target=server.RequestHandlerClass.warm_navigation, daemon=True).start()
    url = f'{args.public_origin}{base_path}/' if args.database else f'http://127.0.0.1:{server.server_port}/proof/'
    print(f'校对网页：{url} （Ctrl+C 关闭）', flush=True)
    if args.open_browser:
        import webbrowser
        threading.Timer(0.3, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    if server.restart_requested:
        os.execv(sys.executable, [sys.executable, *sys.orig_argv[1:]])
