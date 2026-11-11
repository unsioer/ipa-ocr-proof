import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).absolute().parents[1]/'scripts'))
from benchmark_ocr_api import dump,digest,write_csv
from compare_ocr_api_runs import compare_runs


class ComparisonTests(unittest.TestCase):
    def fixture(self,root,mid,success):
        folder=root/mid;folder.mkdir()
        rows=[dict(record_id=rid,编号='009-1',人工识别结果='a³³',人工存疑='False',PDF页='32') for rid in ['r1','r2']]
        write_csv(folder/'reference.csv',rows,list(rows[0]))
        identity={k:'same' for k in ['source_sha256','prompt','postprocessing','postprocessing_code_sha256','phonology_reference_sha256','phonology_rules_sha256']}
        identity['config']=dict(models=[dict(id=mid,model=mid)])
        identity['selection']=[dict(record_id=rid,image='fixture.png',image_sha256='fixture') for rid in ['r1','r2']]
        dump(folder/'manifest.json',dict(identity=identity,reference_export_sha256=digest((folder/'reference.csv').read_bytes())))
        events=[dict(model_id=mid,record_id=rid,status='success',ocr_raw='a³³',usage=dict(total_tokens=10)) for rid in success]
        (folder/'events.jsonl').write_text(''.join(json.dumps(e)+'\n' for e in events),encoding='utf-8')
        return folder

    def test_common_subset_and_coverage(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);a=self.fixture(root,'a',['r1','r2']);b=self.fixture(root,'b',['r1'])
            result=compare_runs([a,b],root/'report')
            self.assertEqual(result['common_certain'],1)
            self.assertEqual(result['coverage'][0]['end_to_end_exact_after'],1)
            self.assertEqual(result['coverage'][1]['end_to_end_exact_after'],0.5)
            self.assertTrue((root/'report/模型准确率.csv').read_bytes().startswith(b'\xef\xbb\xbf'))

    def test_prompt_mismatch_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);a=self.fixture(root,'a',['r1']);b=self.fixture(root,'b',['r1'])
            m=json.loads((b/'manifest.json').read_text(encoding='utf-8'));m['identity']['prompt']='different';dump(b/'manifest.json',m)
            with self.assertRaises(ValueError):compare_runs([a,b],root/'report')

    def test_gemini_pair_uses_only_shared_successes(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);a=self.fixture(root,'vapi-gemini-3_8-flash',['r1','r2']);b=self.fixture(root,'qfg-gemini-3_8-flash',['r1'])
            compare_runs([a,b],root/'report')
            result=json.loads((root/'report/comparison.json').read_text(encoding='utf-8'))
            self.assertEqual(result['gemini_source_comparison']['vapi-gemini-3_8-flash']['after']['cells'],1)
            self.assertTrue((root/'report/Gemini来源对比.csv').exists())
