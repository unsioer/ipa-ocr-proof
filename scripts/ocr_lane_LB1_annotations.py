# coding:utf-8
"""Retain visual above-mark annotations and precomposed-mark review status for LB1 batch."""
import json,pathlib
root=pathlib.Path(__file__).absolute().parents[1]
targets={(413,9,1):'u上鼻化或弧形，ũ仅候选',(414,21,1):'ω上帽或弧形，帽形仅候选'}
for pg in (413,414):
 f=root/f'data/ocr/pages/p{pg:04}'
 for name in ('cells_initial.jsonl','cells.jsonl','reviews.jsonl'):
  rows=[json.loads(s) for s in (f/name).read_text(encoding='utf8').splitlines()]
  for r in rows:
   rid=r['record_id']; key=(pg,int(rid.split('-r')[1][:2]),int(rid.split('-c')[1]))
   if key in targets:
    r['source_annotations']=[dict(type='source_above_mark',description=targets[key],encoding_status='needs_review')]
    if name!='cells_initial.jsonl':r['diacritic_status']='needs_review'
  (f/name).write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows),encoding='utf8')
 cells=[json.loads(s) for s in (f/'cells.jsonl').read_text(encoding='utf8').splitlines()]
 mp=f/'manifest.json';m=json.loads(mp.read_text(encoding='utf8'));m['summary']['diacritic_needs_review']=sum(r['diacritic_status']=='needs_review' for r in cells);mp.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
sp=root/'reports/ocr/D390_393-summary.json';s=json.loads(sp.read_text(encoding='utf8'))
for x in s['pages']:
 x.update(json.loads((root/f"data/ocr/pages/p{x['pdf_page']:04}/manifest.json").read_text(encoding='utf8'))['summary'])
sp.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n',encoding='utf8')

