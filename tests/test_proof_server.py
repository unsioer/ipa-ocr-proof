import importlib.util
import csv
import io
import json
import shutil
import tempfile
import threading
import time
import unittest
from pathlib import Path
from urllib.request import Request, build_opener, ProxyHandler
from urllib.error import HTTPError

SPEC = importlib.util.spec_from_file_location('serve_proof', Path(__file__).absolute().parents[1] / 'scripts/serve_proof.py')
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
urlopen = build_opener(ProxyHandler({})).open


class ProofServerTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / 'data/proof').mkdir(parents=True)
        (self.root / 'proof').mkdir()
        (self.root / 'proof/index.html').write_text('proof', encoding='utf-8')
        self.record = dict(record_id='r1', book_entry_id='009-1', headword_raw='雪', dialect_id='01',
                           pdf_page=32, printed_page=9, base_value='m̩³³', base_fingerprint='hash1',
                           sources=[{'method':'human_entered_unverified','raw':'m̩³³'}])
        (self.root / 'data/proof/corpus.jsonl').write_text(json.dumps(self.record, ensure_ascii=False)+'\n', encoding='utf-8')
        self.reviews = self.root / 'test-reviews.jsonl'
        self.start_server()

    def start_server(self):
        self.server = MODULE.make_server(self.root, 0, reviews=self.reviews)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.url = f'http://127.0.0.1:{self.server.server_port}'

    def tearDown(self):
        self.stop_server()
        self.tmp.cleanup()

    def stop_server(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()

    def post(self, **overrides):
        body = dict(record_id='r1', expected_revision=None, base_fingerprint='hash1', value='ṃ³³', note='下点待核', action='draft')
        body.update(overrides)
        return urlopen(Request(self.url+'/api/reviews', json.dumps(body).encode(), {'Content-Type':'application/json'}))

    def test_live_reload_rebuilds_source_and_loads_published_data(self):
        # Create watched files before taking the startup stamps. Otherwise the
        # watcher can publish the fixture itself between the first two reads.
        self.stop_server()
        scripts = self.root / 'scripts'
        scripts.mkdir()
        shutil.copyfile(SPEC.origin, scripts / 'serve_proof.py')
        corpus = self.root / 'data/proof/corpus.jsonl'
        source = self.root / 'data/cells.jsonl'
        source.write_text(corpus.read_text(encoding='utf-8'), encoding='utf-8')
        (scripts / 'build_proof_corpus.py').write_text(
            "from pathlib import Path\n"
            "Path('data/proof/corpus.jsonl').write_bytes(Path('data/cells.jsonl').read_bytes())\n",
            encoding='utf-8')
        self.start_server()
        MODULE.enable_live_reload(self.server, self.root)

        def get(path):
            with urlopen(self.url + path, timeout=2) as response:
                return json.load(response)

        def replace(path, value):
            updated = dict(self.record, postprocessed_value=value)
            path.write_text(json.dumps(updated) + '\n', encoding='utf-8')

        def wait_for_reload(version, expected):
            until = time.monotonic() + 10
            while time.monotonic() < until:
                latest = get('/api/code-version')['version']
                if latest != version:
                    data = get('/api/cell?record_id=r1')
                    self.assertEqual(data['record']['postprocessed_value'], expected)
                    self.assertEqual(data['events'][0]['revision'], review['revision'])
                    return latest
                time.sleep(0.1)
            self.fail('服务没有在原端口发布更新')

        version = get('/api/code-version')['version']
        with self.post() as response:
            review = json.load(response)
        self.assertEqual(get('/api/code-version')['version'], version)
        replace(corpus, 'ɯ³³')
        version = wait_for_reload(version, 'ɯ³³')
        replace(source, 'ɛ³³')
        wait_for_reload(version, 'ɛ³³')

    def test_append_only_conflict_and_restart(self):
        event = json.load(self.post())
        self.assertEqual(event['old_value'], 'm̩³³')
        with self.assertRaises(HTTPError) as error:
            self.post(value='other')
        self.assertEqual(error.exception.code, 409)
        with self.assertRaises(HTTPError) as error:
            self.post(expected_revision=event['revision'], base_fingerprint='stale')
        self.assertEqual(error.exception.code, 409)
        self.post(expected_revision=event['revision'], value='m̩³³', action='confirm', reviewer='甲',
                  text_status='verified', diacritic_status='verified', tone_status='verified').close()
        store = MODULE.ReviewStore([self.record], self.reviews)
        self.assertEqual(len(store.events), 2)
        self.assertEqual(store.latest['r1']['reviewed_by'], 'human')
        self.assertEqual(store.events[0]['note'], '下点待核')
        original = json.loads((self.root/'data/proof/corpus.jsonl').read_text(encoding='utf-8'))
        self.assertEqual(original, self.record)

    def test_frozen_ocr_survives_manual_edit(self):
        folder = self.root/'data/ocr/snapshots'
        sid = 'a' * 64
        (folder/sid).mkdir(parents=True)
        (folder/'current.json').write_text(json.dumps({'snapshot_id': sid}), encoding='utf-8')
        raw = 'record_id,OCR\r\nr1,m̩³³\r\n'.encode('utf-8-sig')
        (folder/sid/'ocr.csv').write_bytes(raw)
        before = urlopen(self.url+'/api/ocr-export?format=csv').read()
        self.post(value='changed manually').close()
        self.assertEqual(urlopen(self.url+'/api/ocr-export?format=csv').read(), before)
        self.assertEqual((folder/sid/'ocr.csv').read_bytes(), raw)
        current = json.loads(urlopen(self.url+'/api/export?format=jsonl').read())
        self.assertEqual(current['current_value'], 'changed manually')
        self.assertEqual(current['base_value'], self.record['base_value'])

    def test_postprocessed_default_yields_to_human_review(self):
        stored = dict(self.record, postprocessed_value='derived default',
                      postprocessing={'rule_id':'test', 'changes':[{'old':'x','new':'y'}]})
        self.stop_server()
        (self.root / 'data/proof/corpus.jsonl').write_text(json.dumps(stored) + '\n', encoding='utf-8')
        self.start_server()
        current = json.loads(urlopen(self.url+'/api/export?format=jsonl').read())
        self.assertEqual(current['current_value'], 'derived default')
        event=json.load(self.post(value='human keeps own spelling'))
        self.assertEqual(event['old_value'],'derived default')
        self.assertEqual(event['source_base_value'],self.record['base_value'])
        self.assertEqual(event['postprocessing'], stored['postprocessing'])
        current=json.loads(urlopen(self.url+'/api/export?format=jsonl').read())
        self.assertEqual(current['current_value'],'human keeps own spelling')

    def test_export_unicode_bom_and_provenance(self):
        self.post().close()
        raw = urlopen(self.url+'/api/export?format=csv').read()
        self.assertTrue(raw.startswith(b'\xef\xbb\xbf'))
        row = next(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))
        self.assertEqual(row['当前读音'], 'm̩³³')
        self.assertEqual(row['人工存疑'], 'False')
        current = json.loads(urlopen(self.url+'/api/export?format=jsonl').read())
        self.assertEqual(current['sources'], self.record['sources'])
        self.assertEqual(current['base_value'], 'm̩³³')
        self.assertEqual(current['current_value'], 'm̩³³')
        self.assertEqual(len(urlopen(self.url+'/api/export?format=history').read().splitlines()), 1)

    def test_confirmation_and_static_boundaries(self):
        event = json.load(self.post(action='confirm', reviewer=''))
        self.assertEqual(event['reviewer'], '未署名')
        self.assertEqual(event['reviewed_by'], 'human')
        self.assertEqual(event['confirmation_scope'], 'whole_cell')
        self.assertEqual(event['text_status'], 'verified')
        self.assertEqual(event['diacritic_status'], 'verified')
        self.assertEqual(event['tone_status'], 'verified')
        info = json.load(urlopen(self.url+'/api/server-info'))
        self.assertEqual(info['confirmation_scope'], 'whole_cell')
        self.assertFalse(info['reviewer_required'])
        with self.assertRaises(HTTPError) as error:
            self.post(text_status='assumed', expected_revision=event['revision'])
        self.assertEqual(error.exception.code, 400)
        self.assertEqual(urlopen(self.url+'/proof/').read(), b'proof')
        for path in ('/.git/config','/data/proof/corpus.jsonl','/proof/%2e%2e/data/proof/corpus.jsonl'):
            with self.assertRaises(HTTPError) as error:
                urlopen(self.url+path)
            self.assertEqual(error.exception.code, 404)

    def test_manual_doubt_still_counts_as_human_confirmation(self):
        event=json.load(self.post(value='mu/?³³',action='confirm'))
        self.assertEqual(event['action'],'confirm')
        self.assertEqual(event['reviewed_by'],'human')
        self.assertTrue(event['manual_uncertainty'])
        self.assertEqual(event['text_status'],'needs_review')
        current=json.loads(urlopen(self.url+'/api/export?format=jsonl').read())
        self.assertTrue(current['manual_uncertainty'])
        self.assertEqual(current['current_value'],'mu/?³³')
        self.assertEqual(current['current_review']['action'],'confirm')
        raw=urlopen(self.url+'/api/export?format=csv').read()
        self.assertTrue(raw.startswith(b'\xef\xbb\xbf'))
        self.assertIn('mu/?³³',raw.decode('utf-8-sig'))
        self.assertEqual(next(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))['人工存疑'],'True')
        second=json.load(self.post(value='mu³³',action='confirm',expected_revision=event['revision']))
        self.assertFalse(second['manual_uncertainty'])
        self.assertEqual(second['text_status'],'verified')
        self.assertEqual(self.server.review_store.events[0]['value'],'mu/?³³')

    def test_duplicate_listener_is_rejected(self):
        with self.assertRaises(OSError):
            MODULE.make_server(self.root, self.server.server_port)

    def test_auto_port_skips_occupied_listener(self):
        server = MODULE.make_server(self.root, self.server.server_port, auto_port=True)
        try:
            self.assertGreater(server.server_port, self.server.server_port)
            self.assertEqual(server.server_address[0], '127.0.0.1')
        finally:
            server.server_close()

    def test_auto_port_keeps_available_port_and_validates_range(self):
        server = MODULE.make_server(self.root, 0, auto_port=True)
        server.server_close()
        with self.assertRaises(ValueError):
            MODULE.make_server(self.root, 65536, auto_port=True)

    def test_cross_origin_write_is_rejected(self):
        body = dict(record_id='r1', expected_revision=None, base_fingerprint='hash1', value='x')
        request = Request(self.url+'/api/reviews', json.dumps(body).encode(),
                          {'Content-Type':'application/json', 'Origin':'https://example.invalid'})
        with self.assertRaises(HTTPError) as error:
            urlopen(request)
        self.assertEqual(error.exception.code, 403)
        self.assertFalse(self.reviews.exists())

    def test_canonical_local_log_is_read_only(self):
        legacy = self.root / 'data/proof/reviews.jsonl'
        for path in (None, legacy):
            handler, _ = MODULE.make_handler(self.root, path)
            self.server.RequestHandlerClass = handler
            bootstrap = json.load(urlopen(self.url + '/api/bootstrap'))
            self.assertFalse(bootstrap['writable'])
            with self.assertRaises(HTTPError) as error:
                self.post()
            self.assertEqual(error.exception.code, 403)
        self.assertFalse(legacy.exists())

    def test_source_update_invalidates_current_review_and_preserves_chain(self):
        first = json.load(self.post(value='旧校订', action='confirm', reviewer='甲',
                                    text_status='verified', diacritic_status='verified', tone_status='verified'))
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()
        self.record.update(base_value='最新人工录入', base_fingerprint='hash2')
        (self.root/'data/proof/corpus.jsonl').write_text(json.dumps(self.record, ensure_ascii=False)+'\n', encoding='utf-8')
        self.server = MODULE.make_server(self.root, 0, reviews=self.reviews)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.url = f'http://127.0.0.1:{self.server.server_port}'
        current = json.loads(urlopen(self.url+'/api/export?format=jsonl').read())
        self.assertTrue(current['source_conflict'])
        self.assertIsNone(current['current_review'])
        self.assertEqual(current['current_value'], '最新人工录入')
        self.assertEqual(current['stale_review']['value'], '旧校订')
        import csv
        import io
        row = next(csv.DictReader(io.StringIO(urlopen(self.url+'/api/export?format=csv').read().decode('utf-8-sig'))))
        self.assertEqual(row['当前读音'], '最新人工录入')
        self.assertEqual(row['保存方式'], '')
        self.assertEqual(row['stale_revision'], first['revision'])
        second = json.load(self.post(base_fingerprint='hash2', expected_revision=first['revision'], value='新校订'))
        self.assertEqual(second['old_value'], '最新人工录入')
        self.assertEqual(second['previous_review_value'], '旧校订')
        self.assertEqual(second['previous_revision'], first['revision'])
        current = json.loads(urlopen(self.url+'/api/export?format=jsonl').read())
        self.assertFalse(current['source_conflict'])
        self.assertEqual(current['current_value'], '新校订')


if __name__ == '__main__':
    unittest.main()
