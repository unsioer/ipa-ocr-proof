import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).absolute().parents[1]/'scripts'))
from export_confirmed import export


class ConfirmedExportTests(unittest.TestCase):
    def test_selection_independent_candidate_unicode_and_images(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            for path in ('data/proof','data/ocr/snapshots/s1','derived'):(root/path).mkdir(parents=True,exist_ok=True)
            records=[];events=[];ocr=[]
            for n,value,action,fp in [(1,'human/?','confirm','f'),(2,'  ','confirm','f'),(3,'draft','draft','f'),(4,'stale','confirm','old')]:
                rid=f'r{n}';(root/f'derived/{rid}.png').write_bytes(b'image'+bytes([n]))
                records.append(dict(record_id=rid,base_fingerprint='f',base_value='manual source',dialect_id='01',crop_path=f'derived/{rid}.png'))
                events.append(dict(record_id=rid,base_fingerprint=fp,value=value,action=action,revision=str(n)))
                ocr.append(dict(record_id=rid,agent_candidate='g'+'a\u0331'+'³³',reviewer='agent:Codex'))
            for path,items in [('data/proof/corpus.jsonl',records),('data/proof/reviews.jsonl',events),('data/ocr/snapshots/s1/ocr.jsonl',ocr)]:
                (root/path).write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in items),encoding='utf-8')
            (root/'data/ocr/snapshots/current.json').write_text('{"snapshot_id":"s1"}',encoding='utf-8')
            before=(root/'data/proof/reviews.jsonl').read_bytes()
            folder,summary=export(root,root/'out')
            self.assertEqual(summary['records'],1)
            self.assertEqual(summary['excluded_blank_confirmations'],1)
            self.assertEqual(summary['excluded_stale_reviews'],1)
            self.assertEqual(summary['excluded_drafts'],1)
            target=folder/'已确认词汇.csv'
            self.assertTrue(target.read_bytes().startswith(b'\xef\xbb\xbf'))
            with target.open(encoding='utf-8-sig',newline='') as source:row=next(csv.DictReader(source))
            self.assertEqual(row['ChatGPT识别结果_后处理前'],'ga\u0331³³')
            self.assertEqual(row['后处理后结果'],'ɡa\u0320³³')
            self.assertEqual(row['人工识别结果'],'human/?')
            self.assertEqual((folder/row['图片链接']).read_bytes(),(root/'derived/r1.png').read_bytes())
            self.assertEqual((root/'data/proof/reviews.jsonl').read_bytes(),before)
            self.assertFalse((folder/'导出未完成.txt').exists())
            with self.assertRaises(FileExistsError):export(root,root/'out')

