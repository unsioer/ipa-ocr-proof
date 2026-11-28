# -*- coding: utf-8 -*-
import copy,json,sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).absolute().parents[1]/'scripts'))
from proof_ai_revisions import attach_ai_revisions
from serve_proof import ReviewStore,Catalog

class ProofAiTests(unittest.TestCase):
    def test_layer_human_priority_progress_and_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);p=root/'ai.jsonl'
            record=dict(record_id='r1',book_entry_id='001-1',headword_raw='词',pdf_page=25,base_value='ɣu³³',postprocessed_value='ɣu³³',base_fingerprint='fp')
            original=copy.deepcopy(record)
            event=dict(record_id='r1',revision='ai1',timestamp='now',reviewer='agent:Codex',review_scope=['元音'],old_value='ɣu³³',value='ɣɯ³³',note='对图更正',evidence={},base_fingerprint='fp',text_status='unreviewed',diacritic_status='unreviewed',tone_status='unreviewed')
            p.write_text(json.dumps(event)+'\n',encoding='utf-8')
            self.assertEqual(attach_ai_revisions([record],p),1)
            self.assertEqual(record['postprocessed_value'],'ɣɯ³³');self.assertEqual(record['base_value'],original['base_value'])
            store=ReviewStore([record],root/'reviews.jsonl');catalog=Catalog([record],store)
            self.assertEqual(catalog.browse({})['progress']['confirmed'],0)
            self.assertEqual(catalog.browse({'filter':['ai']})['cell_count'],1)
            human=store.save(dict(record_id='r1',expected_revision=None,base_fingerprint='fp',value='human',action='confirm'))
            self.assertEqual(human['old_value'],'ɣɯ³³');self.assertEqual(catalog.state(record)[3],'human')
            self.assertEqual(catalog.browse({})['progress']['confirmed'],1)
            self.assertEqual(record['historical_revisions'][0]['new_value'],'ɣɯ³³')
            stale=copy.deepcopy(original);stale['base_fingerprint']='new'
            self.assertEqual(attach_ai_revisions([stale],p),0)
            self.assertEqual(stale['postprocessed_value'],'ɣu³³')
            conflict=copy.deepcopy(original);conflict['postprocessed_value']='new'
            self.assertEqual(attach_ai_revisions([conflict],p),0)
            self.assertEqual(conflict['postprocessed_value'],'new')
