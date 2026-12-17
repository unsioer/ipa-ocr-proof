import csv
import hashlib
import io
import json
import os
import re
import runpy
import sys
import tempfile
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPConnection
from pathlib import Path
from urllib.parse import urlencode


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from export_shared_confirmations import export_shared_confirmations

ACCOUNTS = runpy.run_path(str(ROOT / 'scripts/proof_accounts.py'))
SERVER = runpy.run_path(str(ROOT / 'scripts/serve_proof.py'))
ORIGIN = 'https://enatsu.top'
PREFIX = '/ipa-ocr-proof'
PASSWORD = 'test passphrase only'
MYSQL_TEST_SCHEMA = os.environ.get('IPA_PROOF_MYSQL_TEST_SCHEMA')
RECORD = dict(record_id='r1', book_entry_id='002-1', headword_raw='天', dialect_id='01',
              pdf_page=25, printed_page=2, base_value='m̩³³', base_fingerprint='source1')


class CollaborationHttpTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.root = root
        (root / 'data/proof').mkdir(parents=True)
        (root / 'data/proof/corpus.jsonl').write_text(json.dumps(RECORD) + '\n', encoding='utf-8')
        (root / 'derived').mkdir()
        (root / 'derived/scan.png').write_bytes(b'scan')
        (root / 'proof').mkdir()
        (root / 'proof/index.html').write_bytes((ROOT / 'proof/index.html').read_bytes())
        (root / 'proof/login.css').write_bytes((ROOT / 'proof/login.css').read_bytes())
        self.database_path = root / 'team.sqlite3'
        if MYSQL_TEST_SCHEMA:
            if not re.fullmatch(r'ipa_ocr_qa_[a-z0-9_]+', MYSQL_TEST_SCHEMA):
                raise ValueError('MySQL tests require a dedicated ipa_ocr_qa_* schema')
            self.database_path = 'mysql:' + MYSQL_TEST_SCHEMA
        self.database = ACCOUNTS['Database'](self.database_path, initialize=True)
        if MYSQL_TEST_SCHEMA:
            with self.database.connect(write=True) as connection:
                for table in reversed(ACCOUNTS['TRANSFER_FIELDS']):
                    connection.execute(f'DELETE FROM {table}')
        for name in ('Jianheng', 'Reader'):
            self.database.set_password(name, PASSWORD, create=True)
        self.server = SERVER['make_server'](root, 0, database_path=self.database_path,
                                            base_path=PREFIX, public_origin=ORIGIN)
        self.addCleanup(self.server.server_close)
        thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(thread.join)
        self.addCleanup(self.server.shutdown)
        self.corpus_version = self.server.review_store.corpus_version

    def request(self, path, *, data=None, cookie=None, origin=ORIGIN, mounted=True, extra_headers=None):
        headers = {'Origin': origin} if origin is not None else {}
        headers.update(extra_headers or {})
        if cookie:
            headers['Cookie'] = cookie
        if isinstance(data, dict):
            headers['Content-Type'] = 'application/json'
            data = json.dumps(data).encode()
        elif data is not None:
            headers['Content-Type'] = 'application/x-www-form-urlencoded'
        connection = HTTPConnection('127.0.0.1', self.server.server_port, timeout=8)
        try:
            connection.request('GET' if data is None else 'POST', (PREFIX if mounted else '') + path, data, headers)
            response = connection.getresponse()
            return response.status, dict(response.getheaders()), response.read()
        finally:
            connection.close()

    def login(self, username):
        status, headers, _ = self.request('/login', data=urlencode(dict(username=username, password=PASSWORD)))
        self.assertEqual(status, 303)
        self.assertEqual(headers['Location'], PREFIX + '/')
        self.assertIn(f'Path={PREFIX}/; Max-Age=43200; Secure; HttpOnly; SameSite=Strict', headers['Set-Cookie'])
        return headers['Set-Cookie'].split(';')[0]

    def save(self, cookie, **overrides):
        data = dict(record_id='r1', base_fingerprint='source1', value='m̩³⁵', reviewer='spoofed',
                    expected_revision=None, expected_draft_revision=None, action='draft',
                    expected_corpus_version=self.corpus_version)
        return self.request('/api/reviews', data=data | overrides, cookie=cookie)

    def test_wide_export_uses_shared_current_value(self):
        path = '/api/export?format=wide'
        self.assertEqual(self.request(path)[0], 401)
        cookie = self.login('Jianheng')
        status, _, body = self.save(cookie)
        self.assertEqual(status, 201)
        draft_revision = json.loads(body)['revision']

        def download(expected):
            status, headers, body = self.request(path, cookie=cookie)
            self.assertEqual(status, 200)
            self.assertIn('proof-current-by-dialect.csv', headers['Content-Disposition'])
            self.assertTrue(body.startswith(b'\xef\xbb\xbf'))
            self.assertEqual(list(csv.reader(io.StringIO(body.decode('utf-8-sig')))),
                             [['编号', '词义', '01'], ['002-1', '天', expected]])

        download('m̩³³')
        self.assertEqual(self.save(cookie, action='confirm', value='',
                                   expected_draft_revision=draft_revision)[0], 201)
        download('')

    def test_account_lifecycle(self):
        with self.database.connect(write=True) as c:
            c.execute("INSERT INTO account_access VALUES('jianheng','admin')")
        admin=self.login('Jianheng')
        reader=self.login('Reader')
        def post(path, cookie=None, **fields):
            return self.request(path,data=urlencode(fields),cookie=cookie)[0]
        page=self.request('/register')[2].decode()
        self.assertIn('a–z', page)
        self.assertIn('空格或符号', page)
        short='小写 a_12'
        self.assertIn('8–20 个字符', page)
        for value,code in ((short,400),('长'*21,400),(short+'!',303)):
            self.assertEqual(post('/register',id='boundary',name='边界',password=value,repeat=value),code)
        new=dict(id='_new',name='汉字名字',password=PASSWORD,repeat=PASSWORD)
        self.assertEqual(post('/register',**(new | {'id':'Bad-ID'})),400)
        self.assertEqual(post('/register',**new),303)
        self.assertEqual(post('/register',**new),400)
        self.assertEqual(post('/login',username='_new',password=PASSWORD),401)
        self.assertEqual(json.loads(self.request('/api/membership',cookie=admin)[2])['pending'],2)
        authorize=dict(id='_new',state='pending/0',action='authorize',level='user')
        self.assertEqual(post('/admin',reader,**authorize),403)
        self.assertEqual(self.request('/admin',cookie=reader)[0],403)
        self.assertEqual(self.request('/admin',data=urlencode(authorize),cookie=admin,origin=None)[0],403)
        self.assertEqual(post('/admin',admin,**authorize),303)
        self.assertEqual(post('/admin',admin,**authorize),400)
        token=self.login('_new')
        self.assertEqual(post('/profile',token,name='新署名',current='wrong'),400)
        self.assertEqual(post('/profile',token,name='新署名',current=PASSWORD),303)
        self.assertEqual(json.loads(self.request('/api/bootstrap',cookie=token)[2])['user']['name'],'新署名')
        changed='读🙂'*10
        over_limit=changed+'a'
        self.assertEqual(post('/profile',token,name='新署名',current=PASSWORD,password=over_limit,repeat=over_limit),400)
        self.assertEqual(post('/admin',admin,id='_new',state='user/1',action='reset',password=over_limit,repeat=over_limit),400)
        with self.assertRaises(ValueError):
            self.database.set_password('_new',over_limit)
        self.assertEqual(post('/profile',token,name='新署名',current=PASSWORD,password=changed,repeat=changed),303)
        self.assertEqual(self.request('/api/bootstrap',cookie=token)[0],401)
        self.assertEqual(post('/login',username='_new',password=PASSWORD),401)
        self.assertEqual(post('/login',username='_new',password=changed),303)
        self.assertEqual(post('/admin',admin,id='_new',state='user/1',action='reset',password=PASSWORD,repeat=PASSWORD),303)
        token=self.login('_new')
        self.assertEqual(post('/admin',admin,id='_new',state='user/1',action='disable'),303)
        self.assertEqual(self.request('/api/bootstrap',cookie=token)[0],401)
        self.assertEqual(post('/login',username='_new',password=PASSWORD),401)
        self.assertEqual(post('/admin',admin,id='jianheng',state='admin/1',action='disable'),400)
        self.assertEqual(post('/admin',admin,id='_new',state='user/0',action='authorize',level='admin'),303)
        self.assertEqual(self.request('/admin',cookie=self.login('_new'))[0],200)

    def test_mount_auth_origin_and_revocation(self):
        self.assertEqual(self.request('')[:2][1]['Location'], PREFIX + '/')
        self.assertEqual(self.request('/')[1]['Location'], PREFIX + '/login')
        for route in ('/api/bootstrap', '/api/export', '/derived/scan.png', '/proof/style.css'):
            self.assertEqual(self.request(route)[0], 401)
        self.assertEqual(self.request('/api/bootstrap', mounted=False)[0], 404)
        self.assertEqual(self.request('/login', data='username=Jianheng', origin=None)[0], 403)
        self.assertEqual(self.request('/login', data='username=Jianheng&password=wrong')[0], 401)
        cookie = self.login('Jianheng')
        self.assertIn(f'<base href="{PREFIX}/proof/">'.encode(), self.request('/', cookie=cookie)[2])
        self.assertEqual(self.request('/derived/scan.png', cookie=cookie)[2], b'scan')
        self.assertEqual(self.request('/api/reviews', data={}, cookie=cookie, origin='http://enatsu.top')[0], 403)
        self.assertEqual(self.request('/logout', data='', cookie=cookie)[0], 303)
        self.assertEqual(self.request('/api/bootstrap', cookie=cookie)[0], 401)
        cookie = self.login('Jianheng')
        self.database.set_password('Jianheng', 'replacement password')
        self.assertEqual(self.request('/api/bootstrap', cookie=cookie)[0], 401)
        self.database.set_active('Reader', False)
        denied = self.request('/login', data=urlencode(dict(username='Reader', password=PASSWORD)))
        self.assertEqual(denied[0], 401)

    def test_private_image_revalidation(self):
        cookie = self.login('Reader')
        path = '/derived/scan.png'
        code, headers, body = self.request(path, cookie=cookie)
        self.assertEqual((code, body), (200, b'scan'))
        self.assertEqual(headers['Cache-Control'], 'private, no-cache')
        self.assertEqual(headers['Vary'], 'Cookie')
        conditional = {'If-None-Match': headers['ETag']}
        code, cached, body = self.request(path, cookie=cookie, extra_headers=conditional)
        self.assertEqual((code, cached['ETag'], body), (304, headers['ETag'], b''))
        (self.root/'derived/scan.png').write_bytes(b'updated')
        self.assertEqual(self.request(path, cookie=cookie, extra_headers=conditional)[2], b'updated')
        self.database.set_active('Reader', False)
        code, denied, _ = self.request(path, cookie=cookie, extra_headers=conditional)
        self.assertEqual((code, denied['Cache-Control']), (401, 'no-store'))

    def test_login_page_styles_and_escaped_form_feedback(self):
        status, _, body = self.request('/login')
        self.assertEqual(status, 200)
        self.assertIn(f'href="{PREFIX}/login.css"'.encode(), body)
        self.assertIn(f'action="{PREFIX}/login"'.encode(), body)
        status, headers, css = self.request('/login.css')
        self.assertEqual(status, 200)
        self.assertEqual(headers['Content-Type'], 'text/css; charset=utf-8')
        self.assertIn(b'.login-panel', css)
        self.assertEqual(self.request('/login.css', mounted=False)[0], 404)
        status, _, body = self.request('/login', data=urlencode(dict(username='Reader"<', password='invalid-test-input')))
        self.assertEqual(status, 401)
        self.assertIn(b'role="alert"', body)
        self.assertIn(b'value="Reader&quot;&lt;"', body)
        self.assertNotIn(b'invalid-test-input', body)

    def test_private_drafts_shared_confirmation_and_exports(self):
        a = self.login('Jianheng')
        b = self.login('Reader')
        saved = self.save(a, value='a-private', chinese_loanword=True)
        self.assertEqual(saved[0], 201)
        a_draft = json.loads(saved[2])
        self.assertIs(a_draft['chinese_loanword'], True)
        self.assertEqual(a_draft['reviewer'], 'Jianheng')
        b_saved = self.save(b, value='b-private')
        self.assertEqual(b_saved[0], 201)
        b_draft = json.loads(b_saved[2])
        self.assertIs(b_draft['chinese_loanword'], False)
        word = json.loads(self.request('/api/word?word=002-1', cookie=b)[2])
        self.assertEqual(word['reviews'], {})
        self.assertEqual(word['drafts']['r1']['value'], 'b-private')
        initial = json.loads(self.request('/api/export?format=jsonl', cookie=a)[2])
        self.assertEqual(initial['current_value'], RECORD['base_value'])
        confirmed = self.save(a, action='confirm', value='m̩³⁵/?', note='=1+1', chinese_loanword=True, expected_draft_revision=a_draft['revision'])
        self.assertEqual(confirmed[0], 201)
        current = json.loads(confirmed[2])
        pulse = dict(tab_id='b'*32, sequence=1, record_id='r1', activity='viewing')
        version = json.loads(self.request('/api/presence', data=pulse, cookie=b)[2])['shared_version']
        filtered = json.loads(self.request('/api/word?word=002-1&filter=pending&pinned=r1', cookie=b)[2])
        self.assertEqual(word['shared_version'], 0)
        self.assertGreater(version, word['shared_version'])
        self.assertEqual(filtered['shared_version'], version)
        self.assertEqual(filtered['records'], [])
        self.assertEqual(filtered['pinned_review']['revision'], current['revision'])
        self.assertEqual(filtered['pinned_draft']['value'], 'b-private')
        # The compact list projection must agree with the full single-word view.
        for cookie, query, expected in (
                (a, 'filter=drafts', 0), (b, 'filter=drafts', 1),
                (b, 'filter=manual-doubt&reviewer=account:jianheng', 1),
                (b, 'filter=confirmed&reviewer=account:reader', 0),
                (b, 'filter=pending', 0), (a, 'filter=edited', 1)):
            listing = json.loads(self.request('/api/words?' + query, cookie=cookie)[2])
            self.assertEqual(listing['cell_count'], expected, query)
            self.assertEqual(listing['shared_version'], version)
            self.assertNotIn('private', json.dumps(listing))
        self.assertEqual(self.save(b, action='confirm', expected_draft_revision=b_draft['revision'])[0], 409)
        self.assertEqual(self.save(b, expected_revision=current['revision'],
                                   expected_draft_revision=b_draft['revision'], expected_author_id='jianheng')[0], 409)
        word = json.loads(self.request('/api/word?word=002-1', cookie=b)[2])
        self.assertEqual(word['reviews']['r1']['value'], 'm̩³⁵/?')
        self.assertIs(word['reviews']['r1']['chinese_loanword'], True)
        self.assertEqual(word['drafts']['r1']['value'], 'b-private')
        detail = self.request('/api/cell?record_id=r1', cookie=b)[2]
        self.assertIn(b'b-private', detail)
        self.assertNotIn(b'a-private', detail)
        history = self.request('/api/export?format=history', cookie=b)[2]
        self.assertNotIn(b'a-private', history)
        self.assertIn(b'b-private', history)
        self.assertEqual(self.request('/api/export?format=drafts', cookie=a)[2], b'')
        self.assertEqual(json.loads(self.request('/api/export?format=drafts', cookie=b)[2])['value'], 'b-private')
        csv_bytes = self.request('/api/export?format=confirmed', cookie=b)[2]
        self.assertTrue(csv_bytes.startswith(b'\xef\xbb\xbf'))
        row, = csv.DictReader(io.StringIO(csv_bytes.decode('utf-8-sig')))
        self.assertEqual(row['汉借词'], 'True')
        self.assertEqual((row['当前读音'], row['校对者'], row['备注']), ('m̩³⁵/?', 'Jianheng', "'=1+1"))

    def test_navigation_generation_and_combined_response(self):
        if MYSQL_TEST_SCHEMA:
            self.skipTest('SQLite fixture emulates the MySQL generation triggers')
        a, b = self.login('Jianheng'), self.login('Reader')
        with self.database.connect(write=True) as c:
            c.execute("INSERT INTO settings VALUES('navigation_generation','0')")
            for op in ('INSERT','UPDATE','DELETE'):
                c.execute(f"""CREATE TRIGGER gen_{op} AFTER {op} ON review_events
                    BEGIN UPDATE settings SET value=value+1 WHERE key='navigation_generation'; END""")
        def listing(cookie, query=''):
            return json.loads(self.request('/api/words?include_word=1'+query, cookie=cookie)[2])
        self.assertEqual(listing(a)['progress']['confirmed'],0)
        self.assertEqual(self.save(a,action='confirm',value='abc')[0],201)
        saved = listing(b)
        self.assertEqual(saved['progress']['confirmed'],1)
        self.assertEqual(saved['selected_word']['reviews']['r1']['value'],'abc')
        self.assertEqual(saved['shared_version'],saved['selected_word']['shared_version'])
        self.assertNotIn('selected_word',listing(b,'&after=r1'))
        self.assertEqual(listing(b,'&q=abc')['cell_count'],1)
        with self.database.connect(write=True) as c:
            row = c.execute("SELECT payload FROM review_events WHERE shared=1").fetchone()
            payload = dict(json.loads(row['payload']),value='xyz')
            c.execute('UPDATE review_events SET payload=? WHERE shared=1',(json.dumps(payload),))
        self.assertEqual(listing(b,'&q=abc')['cell_count'],0)
        self.assertEqual(listing(a,'&q=xyz')['cell_count'],1)
        with self.database.connect(write=True) as c:
            c.execute('DELETE FROM review_events')
        self.assertEqual(listing(b)['progress']['confirmed'],0)
        self.assertEqual(self.save(a,value='private')[0],201)
        self.assertEqual(listing(a,'&filter=drafts')['cell_count'],1)
        self.assertEqual(listing(b,'&filter=drafts')['cell_count'],0)
        self.assertNotIn('private',json.dumps(listing(b)))

    def test_presence_is_authenticated_and_reports_only_peer_location_and_activity(self):
        route = '/api/presence'
        update = dict(tab_id='a'*32, sequence=1, record_id='r1', activity='editing', value='private input')
        self.assertEqual(self.request(route, data=update)[0], 401)
        a, b = self.login('Jianheng'), self.login('Reader')
        self.assertEqual(self.request(route, data=update, cookie=a, origin='https://example.com')[0], 403)
        self.assertEqual(self.request(route, data=update | {'record_id': 'unknown'}, cookie=a)[0], 400)
        status, _, _ = self.request(route, data=update, cookie=a)
        self.assertEqual(status, 200)
        observe = dict(tab_id='b'*32, sequence=1, record_id=None, activity='viewing')
        status, _, response = self.request(route, data=observe, cookie=b)
        self.assertEqual(status, 200)
        snapshot = json.loads(response)
        self.assertEqual(snapshot['code_version'],json.loads(self.request('/api/code-version',cookie=b)[2])['version'])
        self.assertEqual(snapshot['online_count'], 2)
        self.assertEqual([peer['name'] for peer in snapshot['peers']], ['Jianheng'])
        cell, = snapshot['peers'][0]['cells']
        self.assertEqual((cell['record_id'], cell['headword'], cell['activity']), ('r1', '天', 'editing'))
        self.assertNotIn(b'private input', response)

    def test_presence_collapses_tabs_and_rejects_stale_updates_until_expiry(self):
        elapsed = [10]
        tracker = SERVER['Presence']({'r1': RECORD}, clock=lambda: elapsed[0])
        alice, bob = dict(id='a', name='A'), dict(id='b', name='B')
        view = dict(tab_id='a'*32, sequence=1, record_id='r1', activity='viewing')
        edit = view | {'tab_id': 'b'*32, 'activity': 'editing'}
        observe = view | {'tab_id': 'c'*32, 'record_id': None}
        alone = tracker.update(alice, view)
        self.assertEqual(alone['online_count'], 1)
        self.assertEqual(alone['self_location']['cells'][0]['record_id'], 'r1')
        tracker.update(alice, edit)
        snapshot = tracker.update(bob, observe)
        self.assertEqual(snapshot['online_count'], 2)
        cells = snapshot['peers'][0]['cells']
        self.assertEqual([cell['activity'] for cell in cells], ['editing'])
        tracker.update(alice, edit | {'sequence': 2, 'activity': 'away', 'record_id': None})
        tracker.update(alice, edit)
        snapshot = tracker.update(bob, observe | {'sequence': 2})
        self.assertEqual(snapshot['peers'][0]['cells'][0]['activity'], 'viewing')
        elapsed[0] = 31
        snapshot = tracker.update(bob, observe | {'sequence': 3})
        self.assertEqual(snapshot, {'online_count': 1, 'peers': [],
                                    'self_location': {'id': 'b', 'name': 'B', 'cells': []}})

    def test_exports_resolve_placeholder_from_event_owner(self):
        cookie = self.login('Jianheng')
        reader = self.login('Reader')
        with self.database.connect(write=True) as c:
            for revision, action, author, signature in [('old','confirm','jianheng','原署名'),
                                                        ('shared','confirm','jianheng','未署名'),
                                                        ('mine','draft','reader','')]:
                self.database.add_event(c,dict(record_id='r1',revision=revision,action=action,
                                              author_id=author,reviewer=signature,
                                              value='b' if revision=='shared' else 'a',
                                              base_fingerprint=RECORD['base_fingerprint']))
        def export(fmt, token=cookie):
            status, _, content = self.request('/api/export?format='+fmt,cookie=token)
            self.assertEqual(status,200)
            return content.decode('utf-8-sig')
        for fmt in ('csv','confirmed'):
            row=next(csv.DictReader(io.StringIO(export(fmt))))
            self.assertEqual((row['校对者'],row['校对账号']),('Jianheng','jianheng'))
        self.assertEqual(json.loads(export('jsonl'))['current_review']['reviewer'],'Jianheng')
        self.assertEqual([json.loads(line)['reviewer'] for line in export('history').splitlines()],
                         ['原署名','Jianheng'])
        self.assertEqual(json.loads(export('drafts',reader))['reviewer'],'reader')
        with self.database.connect() as c:
            self.assertEqual([e['reviewer'] for e in self.database.shared_confirmations(c)],['原署名','Jianheng'])
            raw=c.execute('SELECT payload FROM review_events WHERE revision=?',('shared',)).fetchone()
            self.assertEqual(json.loads(raw['payload'])['reviewer'],'未署名')

    def test_contributions_and_export_menu(self):
        route='/contributions'
        self.assertEqual(self.request(route)[1]['Location'],PREFIX+'/login')
        a,b=self.login('Jianheng'),self.login('Reader')
        page=self.request('/proof/index.html',cookie=b)[2].decode()
        menu=page.split('<details id="export-menu">',1)[1].split('</details>',1)[0]
        self.assertEqual(menu.count('<a '),7)
        self.assertIn('../api/export?format=wide', menu)
        self.assertIn('href="../contributions"',page)
        draft_status,_,draft_body=self.save(b,action='draft',value='private-draft-value')
        self.assertEqual(draft_status,201)
        first=self.save(a,action='confirm')
        self.assertEqual(first[0],201)
        revision=json.loads(first[2])['revision']
        status,_,body=self.save(a,action='confirm',expected_revision=revision)
        self.assertEqual(status,200)
        self.assertEqual(json.loads(body)['revision'],revision)
        self.assertTrue(json.loads(body)['unchanged'])
        status,_,body=self.save(b,action='confirm',expected_revision=revision,
                                expected_draft_revision=json.loads(draft_body)['revision'])
        self.assertEqual(status,200)
        self.assertEqual(json.loads(body)['revision'],revision)
        self.assertEqual(json.loads(body)['reviewer'],'Jianheng')
        self.assertEqual(self.request('/api/export?format=drafts',cookie=b)[2],b'')
        board=self.request(route,cookie=b)
        self.assertEqual(board[0],200)
        text=board[2].decode()
        self.assertNotIn('private-draft-value',text)
        self.assertIn("Jianheng<small>jianheng</small></th><td>1</td><td>1</td>",text)
        self.assertIn("Reader<small>reader</small></th><td>0</td><td>0</td>",text)
        self.assertEqual(self.request(route,data='',cookie=b)[0],404)
        original=json.loads(first[2])
        duplicate=dict(original,revision='historical-duplicate',author_id='reader',reviewer='Reader',
                       previous_revision=revision,previous_shared_revision=revision)
        with self.database.connect(write=True) as connection:
            self.database.add_event(connection,duplicate)
        status,_,body=self.save(a,action='confirm',note='补充说明',expected_revision=duplicate['revision'])
        self.assertEqual(status,201)
        changed=json.loads(body)['revision']
        for events in (json.loads(self.request('/api/cell?record_id=r1',cookie=a)[2])['events'],
                       map(json.loads,self.request('/api/export?format=history',cookie=a)[2].splitlines())):
            shared=[event for event in events if event['action']=='confirm']
            self.assertEqual([event['revision'] for event in shared],[revision,changed])
            self.assertEqual(shared[-1]['previous_shared_revision'],revision)

    def test_contribution_windows_use_taipei_midnight(self):
        from datetime import datetime, timezone
        from proof_members import contribution_table
        events = [('jianheng', 'a', '2026-11-30T16:00:00Z'),
                  ('reader', 'a', '2026-12-01T09:00:00+08:00'),
                  ('reader', 'b', '2026-11-30T15:59:59Z'),
                  ('reader', 'c', '2026-11-24T16:00:00Z'),
                  ('reader', 'd', '2026-11-24T15:59:59Z')]
        with self.database.connect(write=True) as c:
            for i, (user, rid, stamp) in enumerate(events):
                c.execute('INSERT INTO review_events(revision,record_id,user_id,shared,payload) VALUES(?,?,?,?,?)',
                          (str(i), rid, user, 1, json.dumps({'timestamp': stamp})))
            page = contribution_table(c, datetime(2026, 12, 1, 3, tzinfo=timezone.utc))
        totals = re.findall(r'全体用户</th><td>(\d+)</td><td>(\d+)</td>', page)
        self.assertEqual(totals, [('1', '2'), ('3', '4'), ('4', '5')])

    def test_concurrent_confirms_accept_only_one_writer(self):
        cookies = [self.login(name) for name in ('Jianheng', 'Reader')]
        with ThreadPoolExecutor(max_workers=2) as workers:
            statuses = list(workers.map(lambda cookie: self.save(cookie, action='confirm')[0], cookies))
        self.assertEqual(sorted(statuses), [201, 409])
        self.assertEqual(len(self.request('/api/export?format=history', cookie=cookies[0])[2].splitlines()), 1)

    def test_changes_to_corpus_or_ai_defaults_require_the_new_version(self):
        cookie = self.login('Jianheng')
        draft = json.loads(self.save(cookie)[2])
        self.assertEqual(draft['corpus_version'], self.corpus_version)
        self.assertEqual(self.save(cookie, expected_corpus_version=None)[0], 409)

        updated = RECORD | {'postprocessed_value': 'm̩³¹'}
        corpus = self.root / 'data/proof/corpus.jsonl'
        corpus.write_text(json.dumps(updated) + '\n', encoding='utf-8')
        ai = dict(record_id='r1', revision='ai-1', timestamp='2026-01-01', reviewer='ai',
                  base_fingerprint='source1', old_value='m̩³¹', value='m̩³²', note='',
                  review_scope=[], evidence={}, text_status='unreviewed',
                  diacritic_status='unreviewed', tone_status='unreviewed')
        version = self.corpus_version
        for default in ('m̩³¹', 'm̩³²'):
            if default == ai['value']:
                corpus.with_name('ai-revisions.jsonl').write_text(json.dumps(ai) + '\n', encoding='utf-8')
            handler, _ = SERVER['make_handler'](self.root, database_path=self.database_path,
                                                 base_path=PREFIX, public_origin=ORIGIN)
            self.server.RequestHandlerClass = handler
            word = json.loads(self.request('/api/word?word=002-1', cookie=cookie)[2])
            self.assertEqual(word['records'][0]['postprocessed_value'], default)
            self.assertEqual(word['records'][0]['base_fingerprint'], RECORD['base_fingerprint'])
            self.assertNotEqual(word['corpus_version'], version)
            self.assertEqual(self.save(cookie, expected_corpus_version=version,
                                       expected_draft_revision=draft['revision'])[0], 409)
            version = word['corpus_version']
        accepted = self.save(cookie, action='confirm', expected_corpus_version=version,
                             expected_draft_revision=draft['revision'])
        self.assertEqual(accepted[0], 201)
        self.assertEqual(json.loads(accepted[2])['corpus_version'], version)


class LegacyMigrationTest(unittest.TestCase):
    def test_import_keeps_original_signatures_and_backup_preserves_history(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            original = directory / 'legacy.jsonl'
            entries = [dict(record_id='r1', revision='old-confirm', action='confirm', reviewer='旧名',
                            value='m̩³³', base_fingerprint='source1'),
                       dict(record_id='r1', revision='later-draft', previous_revision='old-confirm',
                            action='draft', reviewer='another', value='m̩³⁵', base_fingerprint='source1')]
            original.write_text(''.join(json.dumps(row) + '\n' for row in entries), encoding='utf-8')
            before = hashlib.sha256(original.read_bytes()).digest()
            database = ACCOUNTS['Database'](directory / 'team.sqlite3', initialize=True)
            self.assertEqual(database.import_reviews(original), 2)
            self.assertEqual(database.import_reviews(original), 0)
            self.assertEqual(hashlib.sha256(original.read_bytes()).digest(), before)
            backup = directory / 'backup.sqlite3'
            database.backup(backup)
            restored = ACCOUNTS['Database'](backup)
            store = SERVER['CollaborationStore']([RECORD], restored, 'test-version')
            with restored.connect() as connection:
                view = store.view(connection, 'jianheng')
                self.assertEqual(view.latest['r1']['value'], 'm̩³³')
                self.assertEqual(view.drafts['r1']['value'], 'm̩³⁵')
                self.assertEqual(view.drafts['r1']['previous_shared_revision'], 'old-confirm')
                self.assertEqual(view.latest['r1']['reviewer'], '旧名')
                self.assertEqual(view.drafts['r1']['reviewer'], 'another')
                self.assertEqual(view.drafts['r1']['author_id'], 'jianheng')
                self.assertIsNone(restored.session_user(connection, None))

    def test_shared_export_is_repeatable_and_excludes_private_draft_content(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            original = directory / 'legacy.jsonl'
            rows = [dict(record_id='r1', revision='d1', action='draft', reviewer='草稿署名',
                         value='private', base_fingerprint='s1'),
                    dict(record_id='r1', revision='r1', previous_revision='d1', action='confirm',
                         reviewer='甲', old_value='private', value='', base_fingerprint='s1'),
                    dict(record_id='r1', revision='r2', previous_revision='r1', action='confirm',
                         reviewer='乙', value='m̩³³/?', base_fingerprint='s2'),
                    dict(record_id='r1', revision='d2', action='draft', reviewer='另一草稿署名',
                         value='private2', base_fingerprint='s2')]
            original.write_text(''.join(json.dumps(row) + '\n' for row in rows), encoding='utf-8')
            database = ACCOUNTS['Database'](directory / 'team.sqlite3', initialize=True)
            database.import_reviews(original)
            confirmations, drafts = ACCOUNTS['read_review_snapshot'](database.path)
            self.assertEqual(confirmations['r1']['revision'], 'r2')
            self.assertEqual(drafts, {'r1': {'d2': 's2'}})
            output = directory / 'shared.jsonl'
            self.assertEqual(export_shared_confirmations(database.path, output), (2, True))
            before = output.read_bytes()
            self.assertEqual(export_shared_confirmations(database.path, output), (2, False))
            self.assertEqual(output.read_bytes(), before)
            text = before.decode('utf-8')
            self.assertNotIn('private', text)
            self.assertNotIn('d1', text)
            self.assertNotIn('author_id', text)
            first, second = map(json.loads, text.splitlines())
            self.assertEqual((first['value'], second['value']), ('', 'm̩³³/?'))
            self.assertEqual(second['previous_shared_revision'], first['revision'])


if __name__ == '__main__':
    unittest.main()
