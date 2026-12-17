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


class ProofNavigationTests(unittest.TestCase):
    def test_dialect_and_current_reviewer_filters_combine(self):
        from types import SimpleNamespace

        rows = [
            dict(record_id=rid, book_entry_id=word, dialect_id=dialect, headword_raw='天',
                 pdf_page=25, base_value='a³³', base_fingerprint='f')
            for rid, word, dialect in [('r1','002-1','01'), ('r2','002-1','02'),
                                       ('r3','002-2','01'), ('r4','002-3','01')]
        ]
        confirmed = dict(value='a³³', base_fingerprint='f', action='confirm',
                         reviewer='甲', author_id='a', timestamp='2026-12-03')
        latest = {'r1': confirmed, 'r2': dict(confirmed, author_id='b', reviewer='乙'),
                  'r3': dict(confirmed, base_fingerprint='stale'),
                  'r4': dict(confirmed, author_id='draft', action='draft')}
        catalog = proof.Catalog(rows, SimpleNamespace(latest=latest, events=[]))
        self.assertEqual([item['id'] for item in catalog.dialects], ['01','02'])
        self.assertEqual({item['id'] for item in catalog.reviewer_options(latest)}, {'account:a','account:b'})
        self.assertEqual(catalog.browse({'dialect':['01']})['cell_count'],3)
        query = {'dialect':['01'], 'reviewer':['account:a'], 'word':['002-1'], 'q':['a']}
        self.assertEqual(catalog.browse(query)['cell_count'],1)
        self.assertEqual([item['record_id'] for item in catalog.word(query)['records']],['r1'])
        self.assertEqual(catalog.browse(dict(query, reviewer=['account:b']))['cell_count'],0)

    def test_current_reading_search_and_export_use_nfd(self):
        row = dict(record_id='r', book_entry_id='002-1', headword_raw='天', pdf_page=25,
                   base_value='õ³³', base_fingerprint='f')
        with tempfile.TemporaryDirectory() as tmp:
            store = proof.ReviewStore([row], Path(tmp) / 'reviews.jsonl')
            catalog = proof.Catalog([row], store)
            self.assertEqual(catalog.browse({'q': ['õ³³']})['cell_count'], 1)
            self.assertEqual(catalog.word({'word': ['002-1']})['records'][0]['postprocessed_value'], 'o\u0303³³')
            historical = {'value': 'ũ\u0331³³', 'base_fingerprint': 'f'}
            result = proof.export_fields(row, historical)
            self.assertEqual(result['current_value'], 'u\u0320\u0303³³')
            self.assertEqual(result['current_review']['value'], 'ũ\u0331³³')
            event = store.save(dict(record_id='r', base_fingerprint='f', value='ṃ\u0331²¹', action='confirm'))
            self.assertEqual(event['value'], 'm\u0329\u0320²¹')

    def test_optional_regex_filters_index_and_word(self):
        rows = [
            dict(record_id=rid, book_entry_id='002-1', headword_raw='天', pdf_page=25,
                 dialect_name='禄劝', base_value=value, base_fingerprint=rid)
            for rid, value in [('first', 'ȵo³³'), ('second', 'ȵo³⁵')]
        ]
        with tempfile.TemporaryDirectory() as tmp:
            catalog = proof.Catalog(rows, proof.ReviewStore(rows, Path(tmp) / 'reviews.jsonl'))
            query = {'q': [r'^ȵ\w³³$'], 'word': ['002-1'], 'page': ['25']}
            self.assertEqual(catalog.browse(query)['cell_count'], 0)
            regex_query = dict(query, regex=['1'])
            for search in (query, regex_query):
                self.assertEqual(catalog.browse(dict(search, q=['禄劝']))['cell_count'], 0)
                self.assertEqual(catalog.browse(dict(search, q=['天']))['cell_count'], 2)
            self.assertEqual(catalog.browse(regex_query)['cell_count'], 1)
            self.assertEqual([r['record_id'] for r in catalog.word(regex_query)['records']], ['first'])
            with self.assertRaisesRegex(ValueError, '正则表达式无效'):
                catalog.browse(dict(regex_query, q=['[']))
            with self.assertRaisesRegex(ValueError, '正则搜索超时'):
                proof.regex_matcher(r'^(a+)+$')('a' * 10000 + '!')

    def test_page_jump_returns_group_and_whole_word_counts(self):
        rows = [dict(record_id=str(i), book_entry_id=str(i), headword_raw='word',
                     printed_page=2+i//3, pdf_page=25+i//3, dialect_id='01',
                     base_value='a', base_fingerprint=str(i)) for i in range(205)]
        for rid, dialect, value in [('extra','02','x'), ('blank','03',' '), ('note',None,'x')]:
            rows.append(dict(rows[102], record_id=rid, dialect_id=dialect, base_value=value))
        with tempfile.TemporaryDirectory() as tmp:
            store = proof.ReviewStore(rows, Path(tmp) / 'reviews.jsonl')
            store.save(dict(record_id='extra', base_fingerprint='102', value='x', action='confirm'))
            catalog = proof.Catalog(rows, store)
            result = catalog.browse(dict(jump_page=['36'], filter=['pending']))
            self.assertEqual(result['offset'], 100)
            self.assertEqual(len(result['words']), 100)
            self.assertEqual(result['selection']['book_entry_id'], '102')
            self.assertEqual((result['words'][2]['remaining'],result['words'][2]['nonempty']), (1,2))
            for invalid in ('', '1', '0', '-2', '36.0', '3e1', '71'):
                with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                    catalog.browse(dict(jump_page=[invalid]))
            self.assertIsNone(catalog.browse(dict(jump_page=['036'],q=['absent']))['selection'])
            self.assertEqual(len(catalog.browse(dict(jump_page=['70']))['words']), 5)

    def test_blank_filter_hides_empty_values_even_with_warnings(self):
        rows = [
            dict(record_id=rid, book_entry_id='a', headword_raw='a', pdf_page=32,
                 base_value=value, base_fingerprint=rid, blank_status=status,
                 issues=[{'code': 'NEIGHBOR_OVERFLOW'}])
            for rid, value, status in [
                ('anchor', 'a', 'not_blank'),
                ('blank', '', 'source_blank_agent_checked'),
                ('unknown', '', 'unknown'),
                ('invisible', '\u200b \ufeff\t', 'not_blank'),
                ('next', 'b', 'not_blank'),
            ]
        ]
        with tempfile.TemporaryDirectory() as tmp:
            store = proof.ReviewStore(rows, Path(tmp) / 'reviews.jsonl')
            catalog = proof.Catalog(rows, store)
            filters = {'word': ['a'], 'filter': ['issues']}

            def visible_ids(**options):
                return [r['record_id'] for r in catalog.word({**filters, **options})['records']]

            self.assertEqual(visible_ids(), ['anchor', 'next'])
            self.assertEqual(visible_ids(exclude_blank=['0']), ['anchor', 'blank', 'unknown', 'invisible', 'next'])
            after = {'after': ['anchor'], 'filter': ['issues']}
            self.assertEqual(catalog.browse(after)['selection']['record_id'], 'next')
            self.assertEqual(catalog.browse({**after, 'exclude_blank': ['0']})['selection']['record_id'], 'blank')
            store.save(dict(record_id='blank', base_fingerprint='blank', value='b', action='confirm'))
            self.assertIn('blank', visible_ids())

    def test_pending_page_jump_includes_first_unreviewed_cell_and_is_repeatable(self):
        rows = [dict(record_id=rid, book_entry_id=rid, headword_raw=rid, pdf_page=page,
                     base_value='a³³', base_fingerprint=rid)
                for rid, page in [('a',25), ('b',25), ('c',26)]]
        with tempfile.TemporaryDirectory() as tmp:
            store = proof.ReviewStore(rows, Path(tmp) / 'reviews.jsonl')
            catalog = proof.Catalog(rows, store)
            def jump(anchor):
                return catalog.browse({'after':[anchor], 'pending_from_page':['1']})['selection']['record_id']
            self.assertEqual(jump('b'), 'a')
            self.assertEqual(jump('a'), 'a')
            for rid in ('a','b'):
                store.save(dict(record_id=rid, base_fingerprint=rid, value='a³³', action='confirm'))
            self.assertEqual(jump('b'), 'c')
            self.assertEqual(jump('c'), 'c')

    def test_next_pending_follows_displayed_words_when_source_rows_interleave(self):
        rows = [
            dict(record_id=rid, book_entry_id=word, headword_raw=word, pdf_page=32,
                 base_value='a', base_fingerprint=rid, issues=[{'code': 'TEST'}])
            for rid, word in [('a1', 'a'), ('b1', 'b'), ('a2', 'a'), ('b2', 'b')]
        ]
        with tempfile.TemporaryDirectory() as tmp:
            store = proof.ReviewStore(rows, Path(tmp) / 'reviews.jsonl')
            catalog = proof.Catalog(rows, store)

            def confirm_and_advance(rid):
                store.save(dict(record_id=rid, base_fingerprint=rid, value='a', action='confirm'))
                return catalog.browse({'after': [rid], 'limit': ['1'], 'filter': ['issues']})

            self.assertEqual(confirm_and_advance('a1')['selection']['record_id'], 'a2')
            across = confirm_and_advance('a2')
            self.assertEqual(across['selection']['record_id'], 'b1')
            self.assertEqual(across['offset'], 1)
            self.assertEqual(confirm_and_advance('b1')['selection']['record_id'], 'b2')
            self.assertIsNone(confirm_and_advance('b2')['selection'])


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
                                  issues=[] if rid=='r3' else [dict(code='TEST',message='需核',details='large diagnostic '*5000)]))
        self.source=''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in self.rows)
        (self.root/'data/proof/corpus.jsonl').write_text(self.source,encoding='utf-8')
        self.server=proof.make_server(self.root,0,reviews=self.root/'test-reviews.jsonl')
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

    def test_next_pending_same_word_across_words_and_stops_without_wrapping(self):
        self.assertEqual(self.get('/api/words?after=r1')['selection']['record_id'],'r2')
        self.assertEqual(self.get('/api/words?after=r2')['selection']['record_id'],'r4')
        self.assertIsNone(self.get('/api/words?after=r5')['selection'])
        self.assertIsNone(self.get('/api/words?after=r1&filter=confirmed')['selection'])
        self.save('r2',value='pu³³',action='confirm')
        self.assertEqual(self.get('/api/words?after=r2&filter=pending')['selection']['record_id'],'r4')
        self.assertIsNone(self.get('/api/words?after=r2&page=25')['selection'])
        self.assertEqual(self.get('/api/words?after=r2&kind=human')['selection']['record_id'],'r4')
        with self.assertRaises(HTTPError) as e:self.get('/api/words?after=missing')
        self.assertEqual(e.exception.code,400)

        self.save('r4',action='confirm')
        self.save('r5',action='confirm')
        self.assertIsNone(self.get('/api/words?locate=pending')['selection'])

    def test_empty_unreviewed_issue_can_be_reviewed_with_blanks_included(self):
        row=self.server.review_store.records['r3']
        row['issues']=[{'code':'UNCERTAIN_EMPTY'}]
        self.assertEqual(self.get('/api/words?after=r2')['selection']['record_id'],'r4')
        self.assertEqual(self.get('/api/words?after=r2&filter=issues&exclude_blank=0')['selection']['record_id'],'r3')
        self.assertIn('r3',[r['record_id'] for r in self.get('/api/word?word=002-1&exclude_blank=0')['records']])
        self.save('r3',value='',action='draft')
        self.assertEqual(self.get('/api/words?after=r2&filter=pending&exclude_blank=0')['selection']['record_id'],'r3')
        self.save('r3',value='',action='confirm',expected_revision=self.server.review_store.latest['r3']['revision'])
        self.assertEqual(self.get('/api/words?after=r2&exclude_blank=0')['selection']['record_id'],'r4')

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
