"""Validate actual source-to-proof output boundaries, not just generator internals."""
import csv
import hashlib
import io
import json
import unittest
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).absolute().parents[1]


def jl(path):
    return [json.loads(s) for s in (ROOT/path).read_text(encoding='utf-8').splitlines() if s]


class OutputEvidenceTest(unittest.TestCase):
    def test_latest_manual_roundtrip_and_source_snapshot(self):
        raw = (ROOT/'data/excel_csv/词汇表.csv').read_bytes()
        manifest = json.loads((ROOT/'data/proof/manifest.json').read_text(encoding='utf-8'))
        self.assertEqual(manifest['manual_sha256'], hashlib.sha256(raw).hexdigest())
        self.assertEqual(raw,(ROOT/manifest['manual_snapshot']).read_bytes())
        table = list(csv.reader(io.StringIO(raw.decode('utf-8-sig'))))
        imported = {(r['book_entry_id'],r['dialect_id']):r for r in jl('data/proof/corpus.jsonl') if r['base_provenance']=='human_entered_unverified'}
        self.assertEqual(len(imported),(len(table)-1)*28)
        for row in table[1:]:
            for ci,value in enumerate(row[2:],1):
                record = imported[(row[0],f'{ci:02}')]
                self.assertEqual(record['base_value'],value)
                self.assertEqual(record['sources'][0]['raw'],value)
                self.assertEqual(record['text_status'],'unreviewed')
                self.assertEqual(record['tone_status'],'unreviewed')
        # The manually corrected tone must survive import; old Excel ne3 must not become current again.
        self.assertTrue(imported[('002-3','07')]['base_value'].endswith('ne³³'))

    def test_all_new_cells_have_real_images_and_unclipped_coordinates(self):
        ids=set();total=0;blanks=0
        for page,count in [(32,112),(33,84),(34,112),(35,84)]:
            rows=jl(f'data/ocr/pages/p{page:04}/cells.jsonl')
            self.assertEqual(len(rows),count)
            self.assertEqual({r['dialect_id'] for r in rows},{f'{n:02}' for n in range(1,29)})
            for r in rows:
                self.assertNotIn(r['record_id'],ids);ids.add(r['record_id'])
                self.assertEqual(r['layout_status'],'verified')
                self.assertEqual(r['reviewer'],'agent:Codex-multimodal')
                self.assertIn('Windows.Media.Ocr/en-US',r['ocr_raw_by_method'])
                self.assertEqual(r['book_entry_id'],f"{page-23:03}-{r['word_column']}")
                w,h=r['image_size'];x0,y0,x1,y1=r['bbox_image']
                self.assertTrue(0<=x0<x1<=w and 0<=y0<y1<=h)
                for x,y in r['polygon_image']: self.assertTrue(x0<=x<=x1 and y0<=y<=y1)
                with Image.open(io.BytesIO((ROOT/r['crop_path']).read_bytes())) as crop:
                    self.assertEqual(crop.size,(x1-x0,y1-y0))
                self.assertTrue((ROOT/r['comparison_sheet']).is_file())
                if r['diacritic_status']=='needs_review': self.assertIsNone(r['transcription_diplomatic'])
                if not r['agent_candidate']:
                    blanks+=1;self.assertEqual(r['blank_status'],'source_blank_agent_checked')
                total+=1
        self.assertEqual((total,blanks),(392,18))

    def test_review_revision_chain_and_bom_export(self):
        initial={r['record_id']:r for p in range(32,36) for r in jl(f'data/ocr/pages/p{p:04}/cells_initial.jsonl')}
        current={r['record_id']:r for p in range(32,36) for r in jl(f'data/ocr/pages/p{p:04}/cells.jsonl')}
        revisions=jl('data/ocr/B001_revisions.jsonl')
        self.assertEqual(len(revisions),12)
        for event in revisions:
            r=current[event['record_id']]
            self.assertEqual(event['old_value'],r['ocr_raw_by_method']['agent_visual_initial'])
            self.assertEqual(event['new_value'],r['agent_candidate'])
            self.assertNotEqual(event['old_value'],event['new_value'])
            self.assertEqual(initial[r['record_id']]['bbox_image'],r['bbox_image'])
        for path in (ROOT/'data/ocr/exports').glob('*.csv'):
            self.assertTrue(path.read_bytes().startswith(b'\xef\xbb\xbf'))
        with (ROOT/'data/ocr/exports/batch-B001.csv').open(encoding='utf-8-sig') as stream:
            rows=list(csv.reader(stream))
        self.assertEqual((len(rows),len(rows[0])),(15,30))
        # Preserve visibly printed three-digit 213, rather than a whitelist repair.
        self.assertEqual(current['yndy2016-p0034-t01-r09-c01']['agent_candidate'],'ɕi²¹³ɔ³³')
        corpus=jl('data/proof/corpus.jsonl')
        manifest=json.loads((ROOT/'data/proof/manifest.json').read_text(encoding='utf-8'))
        self.assertEqual(len(corpus),manifest['records'])
        self.assertEqual(len({r['record_id'] for r in corpus}),manifest['records'])

    def test_integrated_pages_labels_and_diacritic_warnings(self):
        corpus=jl('data/proof/corpus.jsonl'); by_id={r['record_id']:r for r in corpus}
        self.assertEqual({r['pdf_page'] for r in corpus},set(range(25,400))|set(range(401,832)))
        expected=set()
        for folder in (ROOT/'data/ocr/pages').glob('p[0-9][0-9][0-9][0-9]'):
            manifest=json.loads((folder/'manifest.json').read_text(encoding='utf-8'))
            if manifest.get('stage')!='agent_reviewed_with_open_issues': continue
            for line in (folder/'cells.jsonl').read_text(encoding='utf-8').splitlines():
                ref=json.loads(line);expected.add(ref['record_id'])
                r=by_id[ref['record_id']]
                self.assertEqual(r['base_value'],ref['agent_candidate'])
                self.assertEqual(r['historical_review']['reviewer'],ref['reviewer'])
        self.assertEqual(expected,{r['record_id'] for r in corpus if r['base_provenance']!='human_entered_unverified'})
        glm=by_id['yndy2016-p0036-t01-r01-c01']
        self.assertIn('GLM-5.3',glm['historical_review']['reviewer'])
        notes=[r for r in corpus if r.get('dialect_association_status')=='not_asserted_source_position_only']
        self.assertEqual(len(notes),56)
        self.assertEqual(sum(bool(r['base_value']) for r in notes),10)
        self.assertTrue(all(r['dialect_id'] is None and r['dialect_name'] is None for r in notes))
        self.assertEqual({r['source_row_number'] for r in notes},set(range(1,29)))
        for path in (ROOT/'data/ocr/runs').glob('body*/metadata-status-overrides.jsonl'):
            for override in jl(path):
                r=by_id[override['record_id']]
                self.assertEqual(r['diacritic_status'],'needs_review')
                self.assertIn(override['code'],[i['code'] for i in r['issues']])
        for page in [824,830]:
            pending=[r for r in corpus if r['pdf_page']==page and r['layout_status']=='needs_review']
            self.assertEqual(len(pending),28)
            self.assertTrue(all(r['layout_geometry_status']=='visible_scan_edge; printed_boundary_unavailable' for r in pending))
        context=by_id['yndy2016-p0810-t01-r01-c03']
        self.assertTrue((ROOT/context['context_crop_path']).is_file())
        clipped=by_id['yndy2016-p0764-t01-r26-c01']
        self.assertEqual(len(clipped['polygon_image']),5)
        self.assertEqual(len(clipped['polygon_image_unclipped']),4)
        self.assertTrue(clipped['historical_layout_revisions'])


if __name__=='__main__': unittest.main()
