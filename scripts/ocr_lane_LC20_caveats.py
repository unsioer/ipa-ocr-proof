# -*- coding:utf-8 -*-
"""Apply documented LC20 layout caveat after batch assembler; no new visual review."""
import json
from pathlib import Path
ROOT=Path(__file__).absolute().parents[1]
def read(p):return [json.loads(l) for l in p.read_text(encoding='utf8').splitlines()]
def write(p,v):p.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in v),encoding='utf8')
p=ROOT/'data/ocr/pages/p0824';cells=read(p/'cells.jsonl');reviews=read(p/'reviews.jsonl')
for rows in [cells,reviews]:
 for r in rows:
  if r['record_id'].endswith('-c04'):
   r['layout_status']='needs_review';r['layout_geometry_status']='visible_scan_edge; printed_boundary_unavailable'
   if 'status' in r:r['status']='needs_review'
   if 'polygon_image' in r:
    r['polygon_image']=[[min(x,845.0),y] for x,y in r['polygon_image']]
    r['source_polygon_clipped']=True
    r['printed_boundary_available']=False
write(p/'cells.jsonl',cells);write(p/'reviews.jsonl',reviews)
m=json.loads((p/'manifest.json').read_text(encoding='utf8'));m['quality_flags']=['source_outer_border_clipped_or_uncertain'];m['notes']='第四列右外框超出扫描域；polygon/bbox仅定位可见域，扫描边缘不代表原书实线。真实右外框位置未知，28格layout_status needs_review；可见读音和调值已核看，未见现存文字被截断，但不能推断扫描域外内容。';m['layout_review']['result']='28 rows and 4 columns checked; first three columns verified; fourth column visible-domain only, printed right frame unavailable and needs_review.';m['layout']['right_boundary_type']='visible_scan_edge; printed_boundary_unavailable';m['summary']['layout_verified']=84;m['summary']['layout_needs_review']=28
(p/'manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
s=ROOT/'reports/ocr/D798_801-summary.json';v=json.loads(s.read_text(encoding='utf8'));v['pages'][-1]=m['summary'];s.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p=ROOT/'data/ocr/pages/p0822'
for name in ['cells.jsonl','reviews.jsonl']:
 rows=read(p/name)
 for r in rows:
  if r['record_id'].endswith('r01-c01'):r['context_crop_path']='derived/ocr/p0822/context-r01c01.png'
 write(p/name,rows)
