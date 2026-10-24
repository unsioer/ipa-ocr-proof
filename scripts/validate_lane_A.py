"""Validate lane A outputs without touching shared indexes or source workbooks."""
import argparse,collections,io,json,hashlib
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).absolute().parents[1]
ap=argparse.ArgumentParser();ap.add_argument('--batch',required=True);ap.add_argument('--metadata',type=Path,required=True);args=ap.parse_args()
batch=args.batch;metas=json.loads(args.metadata.read_text(encoding='utf-8'));rows=[];revs=[]
def read(p):return [json.loads(s) for s in p.read_text(encoding='utf-8').splitlines() if s.strip()]
for m in metas:
 n=m['pdf_page'];f=ROOT/f'data/ocr/pages/p{n:04}';cs=read(f/'cells.jsonl');manifest=json.loads((f/'manifest.json').read_text(encoding='utf-8'))
 assert len(cs)==28*len(m['words'])==manifest['cell_count']
 assert manifest['printed_page']==n-23 and manifest['stage']=='agent_reviewed_with_open_issues'
 assert len(manifest['layout']['ys'])==30
 for c in cs:
  b=c['bbox_image'];w,h=c['image_size'];assert 0<=b[0]<b[2]<=w and 0<=b[1]<b[3]<=h
  im=Image.open(io.BytesIO((ROOT/c['crop_path']).read_bytes()));assert im.size==(b[2]-b[0],b[3]-b[1])
  assert c['layout_status']=='verified' and c['review_scope'] and (ROOT/c['comparison_sheet']).exists()
  assert set(c['ocr_raw_by_method'])=={'agent_visual_initial','Windows.Media.Ocr/en-US'}
  assert c['blank_status']==('source_blank_agent_checked' if not c['agent_candidate'] else 'not_blank')
  assert c['headword_raw']==m['words'][c['word_column']-1]
 rows+=cs;revs+=read(f/'revisions.jsonl')
assert len(rows)==len({c['record_id'] for c in rows})
assert all(c['old_value']!=c['new_value'] for c in revs)
for p in (ROOT/'data/ocr/exports').glob(f'batch-{batch}*.csv'):assert p.read_bytes().startswith(b'\xef\xbb\xbf')
source=json.loads((ROOT/'data/source_manifest.json').read_text(encoding='utf-8'));checks=[]
for s in source['sources']:
 if s['file'].lower().endswith(('.pdf','.xlsx')):
  assert hashlib.sha256((ROOT/s['file']).read_bytes()).hexdigest()==s['sha256'];checks.append(s['file'])
ocr=read(ROOT/f'data/ocr/{batch}_windows_ocr.jsonl')
report=dict(cells=len(rows),words=sum(len(m['words']) for m in metas),pages=[m['pdf_page'] for m in metas],printed_pages=[m['printed_page'] for m in metas],source_blank=sum(not c['agent_candidate'] for c in rows),layout_verified=len(rows),tone_status=dict(collections.Counter(c['tone_status'] for c in rows)),diacritic_status=dict(collections.Counter(c['diacritic_status'] for c in rows)),revisions=len(revs),unique_ids=True,bbox_crop_sizes=True,all_sheets_exist=True,csv_bom=True,original_hashes_unchanged=checks,windows_ocr_cells=len(ocr),windows_ocr_nonempty=sum(bool(v['text']) for v in ocr),excluded_pdf_page=36)
(ROOT/f'reports/ocr/{batch}-validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,ensure_ascii=False))
