import json
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, build_opener, ProxyHandler

sys.path.insert(0,str(Path(__file__).absolute().parents[1]/'scripts'))
import serve_proof as proof

opener=build_opener(ProxyHandler({}))


class LazyProofApiTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
        (self.root/'data/proof').mkdir(parents=True)
        self.rows=[]
        for rid,word,page,value,kind in [('r1','002-1',25,'mu³³','ocr'),('r2','002-1',25,'pu³³','ocr'),
                                         ('r3','002-1',25,'','ocr'),('r4','003-1',26,'manual','human'),
                                         ('r5','003-2',26,'说明','notes')]:
            self.rows.append(dict(record_id=rid,book_entry_id=word,pdf_page=page,printed_page=page-23,
                                  headword_raw='天' if page==25 else '太阳',base_value=value,base_fingerprint=rid+'-fp',
                                  dialect_id=None if kind=='notes' else '01',dialect_name='禄劝',
                                  base_provenance='human_entered_unverified' if kind=='human' else 'agent_ocr',
                                  dialect_association_status='not_asserted_source_position_only' if kind=='notes' else '',
                                  sources=[dict(raw='large evidence '*10000)],historical_revisions=[{'reason':'history '*1000}],
                                  issues=[dict(code='TEST',message='需核',details='large diagnostic '*5000)]))
        self.source=''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in self.rows)
        (self.root/'data/proof/corpus.jsonl').write_text(self.source,encoding='utf-8')
        self.server=proof.make_server(self.root,0)
        self.thread=threading.Thread(target=self.server.serve_forever,daemon=True);self.thread.start()
        self.url=f'http://127.0.0.1:{self.server.server_port}'
        self.save('r1',value='mu/?³³',action='confirm')

    def tearDown(self):
        self.server.shutdown();self.server.server_close();self.thread.join();self.tmp.cleanup()

    def get(self,path):return json.load(opener.open(self.url+path))

    def save(self,rid,**kw):
        body=dict(record_id=rid,base_fingerprint=rid+'-fp',expected_revision=None,value='new',action='draft')
        body.update(kw)
        return json.load(opener.open(Request(self.url+'/api/reviews',json.dumps(body).encode(),{'Content-Type':'application/json'})))

    def test_bootstrap_small_and_legacy_full_load_disabled(self):
        data=self.get('/api/bootstrap');self.assertEqual(data['records'],5);self.assertEqual(len(data['pages']),2)
        self.assertLess(len(json.dumps(data)),2000)
        for path in ('/api/corpus','/api/reviews','/proof/corpus.js'):
            with self.assertRaises(HTTPError) as e:self.get(path)
            self.assertEqual(e.exception.code,410)

    def test_filter_progress_and_first_pending_follow_word_order(self):
        d=self.get('/api/words?limit=1&locate=pending')
        self.assertEqual(d['selection']['record_id'],'r2');self.assertEqual(d['word_count'],3)
        self.assertEqual(d['progress'],{'confirmed':1,'total':4});self.assertEqual(len(d['words']),1)
        confirmed=self.get('/api/words?filter=confirmed')
        self.assertEqual(confirmed['cell_count'],1);self.assertEqual(confirmed['progress'],d['progress'])
        self.assertEqual(self.get('/api/words?filter=manual-doubt')['cell_count'],1)
        self.assertEqual(self.get('/api/words?exclude_blank=0')['progress']['total'],5)
        self.assertEqual(self.get('/api/words?kind=notes')['cell_count'],1)
        self.assertEqual(self.get('/api/words?kind=human')['cell_count'],1)
        self.assertEqual(self.get('/api/words?kind=ocr')['cell_count'],2)

    def test_index_pagination_navigation_and_scoped_empty_result(self):
        d=self.get('/api/words?limit=1&offset=1')
        self.assertEqual(d['words'][0]['book_entry_id'],'003-1');self.assertEqual(d['offset'],1)
        d=self.get('/api/words?limit=1&word=002-1&navigate=next')
        self.assertEqual(d['selection']['record_id'],'r4')
        self.assertEqual(self.get('/api/words?page=25')['cell_count'],2)
        d=self.get('/api/words?q=not-found')
        self.assertEqual(d['progress'],{'confirmed':0,'total':0});self.assertEqual(d['words'],[]);self.assertIsNone(d['selection'])

    def test_word_response_omits_heavy_evidence_and_cell_history_is_scoped(self):
        data=self.get('/api/word?word=002-1')
        self.assertEqual([r['record_id'] for r in data['records']],['r1','r2'])
        self.assertLess(len(json.dumps(data)),5000)
        for r in data['records']:
            self.assertNotIn('sources',r);self.assertNotIn('historical_revisions',r);self.assertNotIn('details',r['issues'][0])
        detail=self.get('/api/cell?record_id=r1')
        self.assertGreater(len(detail['record']['sources'][0]['raw']),100000)
        self.assertEqual(len(detail['events']),1);self.assertEqual(detail['events'][0]['record_id'],'r1')
        self.assertEqual(self.get('/api/cell?record_id=r2')['events'],[])

    def test_saved_confirmation_updates_progress_and_current_value_search(self):
        self.save('r2',value='uniquevalue/?',action='confirm')
        d=self.get('/api/words?limit=1&locate=pending')
        self.assertEqual(d['selection']['record_id'],'r4');self.assertEqual(d['offset'],1)
        self.assertEqual(d['progress']['confirmed'],2)
        self.assertEqual(self.get('/api/words?q=uniquevalue')['cell_count'],1)
        self.assertEqual((self.root/'data/proof/corpus.jsonl').read_text(encoding='utf-8'),self.source)

    def test_stale_confirmation_not_counted_and_bad_queries_rejected(self):
        self.server.review_store.records['r1']['base_fingerprint']='changed'
        self.assertEqual(self.get('/api/words')['progress']['confirmed'],0)
        self.assertEqual(self.get('/api/words?filter=edited')['cell_count'],1)
        for query in ('limit=201','offset=-1','page=..','kind=bad','filter=bad','exclude_blank=x'):
            with self.assertRaises(HTTPError) as e:self.get('/api/words?'+query)
            self.assertEqual(e.exception.code,400)
        for path in ('/api/word?word=missing','/api/cell?record_id=missing'):
            with self.assertRaises(HTTPError) as e:self.get(path)
            self.assertEqual(e.exception.code,404)
