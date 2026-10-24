# -*- coding: utf-8 -*-
import json,io,hashlib,sys
from pathlib import Path
from PIL import Image
R=Path(__file__).absolute().parents[1]
B=sys.argv[1] if len(sys.argv)>1 else 'C137_140';rows=[]
metas=json.loads((R/f'data/ocr/{B}_headwords.json').read_text(encoding='utf-8'));pages=[m['pdf_page'] for m in metas]
for p in pages:
 f=R/f'data/ocr/pages/p{p:04}';a=[json.loads(x) for x in (f/'cells.jsonl').read_text(encoding='utf-8').splitlines()];rows+=a
 assert len(a)==(112 if p%2==0 else 84)
 assert len((f/'reviews.jsonl').read_text(encoding='utf-8').splitlines())==len(a)
 for r in a:
  x0,y0,x1,y1=r['bbox_image'];w,h=r['image_size'];assert 0<=x0<x1<=w and 0<=y0<y1<=h
  assert Image.open(io.BytesIO((R/r['crop_path']).read_bytes())).size==(x1-x0,y1-y0)
  assert len(r['polygon_image'])==4 and (R/r['comparison_sheet']).exists()
  assert r['reviewer']=='agent:Codex-C2-multimodal' and r['ocr_evidence']['status']=='not_run'
  assert r['book_entry_id']==f'{p-23:03}-{r["word_column"]}'
assert len({r['record_id'] for r in rows})==392
for p in (R/'data/ocr/exports').glob('batch-'+B+'*.csv'):assert p.read_bytes().startswith(b'\xef\xbb\xbf')
src=json.loads((R/'data/source_manifest.json').read_text(encoding='utf-8'));pdf=next(s for s in src['sources'] if s['file'].endswith('.pdf'));assert hashlib.sha256((R/pdf['file']).read_bytes()).hexdigest()==pdf['sha256']
v=dict(cells=len(rows),unique_ids=len(rows),bbox_and_crop_valid=len(rows),review_records=len(rows),all_csv_bom=True,pdf_sha256_unchanged=pdf['sha256'],windows_ocr='not_run',shared_or_glm_files_written=False)
(R/f'reports/ocr/{B}-validation.json').write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8');print(json.dumps(v))


