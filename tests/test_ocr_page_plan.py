# -*- coding: utf-8 -*-
import csv
import json
import unittest
from pathlib import Path

ROOT=Path(__file__).absolute().parents[1]

class PagePlanTest(unittest.TestCase):
    def test_source_coverage_and_next_page(self):
        path=ROOT/'data/ocr_page_plan.csv'
        self.assertTrue(path.read_bytes().startswith(b'\xef\xbb\xbf'))
        with path.open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
        by_page={int(r['pdf_page']):r for r in rows}
        self.assertEqual(list(by_page),list(range(1,840)))
        expected=set()
        for n in list(range(32,400))+list(range(401,832)):
            manifest=ROOT/f'data/ocr/pages/p{n:04}/manifest.json'
            if manifest.exists() and json.loads(manifest.read_text(encoding='utf-8')).get('stage')=='agent_reviewed_with_open_issues':
                expected.add(n)
        self.assertEqual({n for n,r in by_page.items() if r['execution_status']=='agent_reviewed_with_open_issues'},expected)
        self.assertEqual({n for n,r in by_page.items() if r['execution_status']=='pilot_done_review_deferred'},set(range(25,32)))
        for n in expected:
            r=by_page[n];m=json.loads((ROOT/r['result_manifest']).read_text(encoding='utf-8'))
            self.assertEqual(int(r['cell_count']),m['cell_count'])
            self.assertEqual(int(r['open_issue_count']),m['summary']['unresolved_cells'])
            self.assertEqual(json.loads(r['execution_quality_flags']),m.get('quality_flags',[]))
        self.assertIn('GLM-5.3',by_page[36]['agent_reviewer'])
        self.assertEqual(by_page[36]['execution_batch_id'],'B002-p0036')
        self.assertEqual(by_page[399]['source_statement_cells'],'56')
        self.assertEqual(by_page[399]['route'],'vocabulary_with_source_notes')
        self.assertEqual(by_page[400]['route'],'divider')
        self.assertEqual(by_page[400]['batch_id'],'')
        for n in [824,830]:
            if n in expected:
                self.assertEqual(by_page[n]['layout_needs_review_cells'],'28')
        remaining=sorted((set(range(32,400))|set(range(401,832)))-expected)
        if remaining:
            self.assertEqual(by_page[remaining[0]]['execution_status'],'not_processed_in_this_pipeline')
            self.assertEqual(by_page[remaining[0]]['priority'],'next')

if __name__=='__main__': unittest.main()
