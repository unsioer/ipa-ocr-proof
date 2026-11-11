import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).absolute().parents[1]/'scripts'))
import benchmark_ocr_api as api
from reparse_api_run import reparse,prepare_resume


class ReparseTests(unittest.TestCase):
    def test_partial_or_invalid_json_remains_failed(self):
        with tempfile.TemporaryDirectory() as temp:
            folder=Path(temp);api.dump(folder/'manifest.json',dict(identity=dict(config=dict(models=[dict(id='m')]))))
            (folder/'partial.txt').write_text('{"choices":',encoding='utf-8')
            event=dict(model_id='m',record_id='r1',attempt=1,status='failed',http_status=200,error_type='ResponseDeadline',response_file='partial.txt')
            (folder/'events.jsonl').write_text(json.dumps(event)+'\n',encoding='utf-8')
            self.assertEqual(reparse(folder)['still_ambiguous_or_invalid'],['r1'])
            self.assertEqual(len((folder/'events.jsonl').read_text(encoding='utf-8').splitlines()),1)

    def test_recover_unique_answer_once_without_network(self):
        with tempfile.TemporaryDirectory() as temp:
            folder=Path(temp)
            api.dump(folder/'manifest.json',dict(identity=dict(config=dict(models=[dict(id='m',api='chat_completions')]))))
            api.dump(folder/'response.json',dict(choices=[dict(finish_reason='stop',message=dict(content='说明：{"text":"a³³"}'))]))
            event=dict(model_id='m',record_id='r1',attempt=1,status='failed',http_status=200,error_type='invalid_response',response_file='response.json')
            (folder/'events.jsonl').write_text(json.dumps(event)+'\n',encoding='utf-8')
            self.assertEqual(reparse(folder)['recovered'],1)
            self.assertEqual(reparse(folder)['recovered'],0)
            self.assertEqual(len((folder/'events.jsonl').read_text(encoding='utf-8').splitlines()),2)
            self.assertEqual(len((folder/'offline-reparse-history.jsonl').read_text(encoding='utf-8').splitlines()),2)

    def test_resume_requires_exact_request_replay(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);(root/'cell.png').write_bytes(b'fixture')
            source=root/'source.csv';rows=[dict(record_id='r1',图片链接='cell.png')];api.write_csv(source,rows,list(rows[0]))
            config=root/'config.json';c=dict(models=[dict(id='m',model='model',api_key_env='TEST',base_url='https://example.invalid/v1')]);api.dump(config,c)
            _,identity=api.prepare(source,c,0,42);identity['client_code_sha256']='old';folder=root/'run';folder.mkdir();api.dump(folder/'manifest.json',dict(identity=identity))
            _,body=api.payload(c['models'][0],root/'cell.png');event=dict(model_id='m',record_id='r1',request_sha256=api.digest(json.dumps(body,ensure_ascii=False).encode('utf-8')))
            (folder/'events.jsonl').write_text(json.dumps(event)+'\n',encoding='utf-8')
            self.assertEqual(prepare_resume(folder,source,config),1)
            event['request_sha256']='changed';(folder/'events.jsonl').write_text(json.dumps(event)+'\n',encoding='utf-8')
            with self.assertRaises(ValueError):prepare_resume(folder,source,config)
