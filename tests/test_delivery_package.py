import sys
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).absolute().parents[1]/'scripts'))
from build_delivery_package import merge_record


class DeliveryMergeTests(unittest.TestCase):
    def setUp(self):
        self.record=dict(record_id='r1',base_value='gɣ³³',postprocessed_value='ɡɤ³³',base_fingerprint='source')

    def test_no_review_uses_derived_without_changing_source(self):
        r=merge_record(self.record,{})
        self.assertEqual(r['current_value'],'ɡɤ³³')
        self.assertEqual(r['human_review_status'],'unreviewed')
        self.assertNotIn('current_value',self.record)

    def test_confirmed_doubt_retains_human_value_and_confirmation(self):
        review=dict(record_id='r1',base_fingerprint='source',action='confirm',value='gɣ/?³³')
        r=merge_record(self.record,{'r1':review})
        self.assertEqual(r['current_value'],'gɣ/?³³')
        self.assertEqual(r['human_review_status'],'confirm')
        self.assertTrue(r['manual_uncertainty'])

    def test_draft_is_preserved_without_counting_confirmation(self):
        review=dict(record_id='r1',base_fingerprint='source',action='draft',value='edited')
        r=merge_record(self.record,{'r1':review})
        self.assertEqual(r['current_value'],'edited')
        self.assertEqual(r['human_review_status'],'draft')

    def test_stale_confirmation_is_retained_as_conflict(self):
        review=dict(record_id='r1',base_fingerprint='old source',action='confirm',value='old')
        r=merge_record(self.record,{'r1':review})
        self.assertEqual(r['current_value'],'ɡɤ³³')
        self.assertEqual(r['human_review_status'],'unreviewed')
        self.assertIs(r['stale_review'],review)
        self.assertTrue(r['source_conflict'])

    def test_explicit_human_blank_is_not_replaced_by_ocr(self):
        review=dict(record_id='r1',base_fingerprint='source',action='confirm',value='')
        self.assertEqual(merge_record(self.record,{'r1':review})['current_value'],'')
