import base64
import contextlib
import io
import json
import os
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).absolute().parents[1]/'scripts'))
import benchmark_ocr_api as api


class APITests(unittest.TestCase):
    def test_response_deadline_preserves_partial_body(self):
        class Response:
            def read1(self,size):return b' '
        with patch.object(api.time,'perf_counter',side_effect=[0,0.4,1.1]):
            with self.assertRaises(api.ResponseDeadline) as error:api.read_body(Response(),1,0)
        self.assertEqual(error.exception.partial,b'  ')

    def fixture(self,root,url):
        image=root/'cell.png';image.write_bytes(base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII='))
        rows=[dict(record_id='r1',编号='002-1',调查点名称='test',调查点编号='01',图片链接='cell.png',人工识别结果='ɡa̠³³',人工存疑='False',人工修订号='rev1')]
        source=root/'source.csv';api.write_csv(source,rows,list(rows[0]))
        config=root/'config.json';api.dump(config,dict(models=[dict(id='a',model='mock-vision',base_url=url,api_key_env='TEST_OCR_API_KEY')],request_interval_seconds=0))
        return source,config

    def test_dry_run_never_uses_network_or_key(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);source,config=self.fixture(root,'https://example.invalid/v1')
            with patch.object(api,'build_opener',side_effect=AssertionError('network')),contextlib.redirect_stdout(io.StringIO()):
                api.run(source,config,root/'run',execute=False)
            self.assertFalse((root/'run').exists())

    def test_extract_protocols_reject_truncated_or_invalid(self):
        response={'choices':[{'finish_reason':'stop','message':{'content':'{"text":"a̠³³"}'}}]}
        self.assertEqual(api.extract(response,'chat_completions')[1],'a̠³³')
        response['choices'][0]['finish_reason']='length'
        with self.assertRaises(ValueError):api.extract(response,'chat_completions')
        response={'status':'completed','output':[{'type':'message','content':[{'type':'output_text','text':'{"text":""}'}]}]}
        self.assertEqual(api.extract(response,'responses')[1],'')

    def test_explained_json_is_recovered_only_when_unambiguous(self):
        self.assertEqual(api.decode_transcription('说明\n{"text":"a³³"}'),('a³³','unique_json_in_explanation'))
        self.assertEqual(api.decode_transcription('{"text":"a"}\n最终答案：\n{"text":"b"}'),('b','explicit_final_json'))
        with self.assertRaises(ValueError):api.decode_transcription('{"text":"a"}\n{"text":"b"}')

    def test_responses_image_request_has_no_answer_or_model_hints(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);source,config=self.fixture(root,'https://example.invalid/v1')
            model=api.load_config(config)['models'][0];model['api']='responses'
            url,body=api.payload(model,root/'cell.png')
            self.assertEqual(url,'https://example.invalid/v1/responses')
            self.assertFalse(body['store']);self.assertFalse(body['stream'])
            self.assertNotIn('messages',body)
            self.assertEqual(body['input'][0]['content'][0]['text'],api.PROMPT)
            self.assertTrue(body['input'][0]['content'][1]['image_url'].startswith('data:image/png;base64,'))

    def test_local_mock_saves_resumes_and_evaluates(self):
        requests=[]
        class Handler(BaseHTTPRequestHandler):
            def log_message(self,*args):pass
            def do_POST(self):
                body=json.loads(self.rfile.read(int(self.headers['Content-Length'])));requests.append(body)
                raw=json.dumps(dict(id='test',model='mock-vision',choices=[dict(finish_reason='stop',message=dict(content='{"text":"ga̱³³"}'))],usage=dict(total_tokens=10)),ensure_ascii=False).encode()
                self.send_response(200);self.end_headers();self.wfile.write(raw)
        server=ThreadingHTTPServer(('127.0.0.1',0),Handler);thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        try:
            with tempfile.TemporaryDirectory() as temp,patch.dict(os.environ,{'TEST_OCR_API_KEY':'test-secret'}),contextlib.redirect_stdout(io.StringIO()):
                root=Path(temp);source,config=self.fixture(root,f'http://127.0.0.1:{server.server_port}/v1');folder=root/'run'
                api.run(source,config,folder,execute=True);api.run(source,config,folder,execute=True)
                self.assertEqual(len(requests),1)
                prompt=requests[0]['messages'][0]['content'][0]['text']
                self.assertNotIn('ɡa̠³³',prompt);self.assertEqual(prompt,api.PROMPT)
                stats=api.evaluate_run(folder)['a'];self.assertEqual(stats['successful_certain:after']['exact_cell_accuracy'],1)
                self.assertEqual(stats['successful_certain:before']['errors']['letter'],1)
                self.assertEqual(stats['successful_certain:before']['errors']['diacritic'],1)
                self.assertEqual(stats['successful_certain:after']['nfd_cer'],0)
                for p in folder.rglob('*'):
                    if p.is_file():self.assertNotIn(b'test-secret',p.read_bytes())
                self.assertFalse((folder/'.run.lock').exists())
                changed=json.loads(config.read_text(encoding='utf-8'));changed['models'][0]['model']='different';api.dump(config,changed)
                with self.assertRaises(ValueError):api.run(source,config,folder,execute=True)
                (folder/'reference.csv').write_text('tampered',encoding='utf-8')
                with self.assertRaises(ValueError):api.evaluate_run(folder)
        finally:server.shutdown();server.server_close();thread.join()

    def test_failures_not_scored_as_blank_or_success(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);source,config=self.fixture(root,'https://example.invalid/v1')
            c=api.load_config(config);rows,identity=api.prepare(source,c,20,42)
            folder=root/'run';folder.mkdir();api.write_csv(folder/'reference.csv',rows,list(rows[0]))
            api.dump(folder/'manifest.json',dict(identity=identity,reference_export_sha256=api.digest((folder/'reference.csv').read_bytes())))
            summary=api.evaluate_run(folder)['a']
            self.assertEqual(summary['successful_cells'],0)
            self.assertIsNone(summary['successful_certain:after']['exact_cell_accuracy'])
            self.assertEqual(summary['end_to_end_exact_after'],0)

    def test_parallel_workers_keep_complete_events(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);source,config=self.fixture(root,'https://example.invalid/v1')
            rows=api.read_rows(source);rows=[dict(rows[0],record_id=f'r{i}') for i in range(12)]
            api.write_csv(source,rows,list(rows[0]))
            c=json.loads(config.read_text(encoding='utf-8'));c['workers']=4;api.dump(config,c)
            class Response:
                status=200;headers={}
                def __enter__(self):return self
                def __exit__(self,*args):pass
                def read(self):return b'{"choices":[{"finish_reason":"stop","message":{"content":"{\\"text\\":\\"a\\"}"}}]}'
            class Opener:
                def open(self,*args,**kwargs):return Response()
            with patch.dict(os.environ,{'TEST_OCR_API_KEY':'secret'}),patch.object(api,'build_opener',return_value=Opener()),contextlib.redirect_stdout(io.StringIO()):
                api.run(source,config,root/'run',limit=0,execute=True)
            events=[json.loads(l) for l in (root/'run/events.jsonl').read_text(encoding='utf-8').splitlines()]
            self.assertEqual(len(events),12)
            self.assertEqual(len({e['record_id'] for e in events}),12)
            self.assertTrue(all(e['status']=='success' for e in events))

