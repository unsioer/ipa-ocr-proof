# -*- coding: utf-8 -*-
import json,csv
from pathlib import Path
root=Path(__file__).absolute().parents[1]
fixes=[('D402_405',426,1,'撩（撩火柴）','擦（擦火柴）'),('D414_417',440,2,'掘（弯）','握（弯）')]
for batch,p,c,old,new in fixes:
 meta=root/f'data/ocr/{batch}_headwords.json'
 arr=json.loads(meta.read_text(encoding='utf8'))
 for m in arr:
  if m['pdf_page']==p:assert m['words'][c-1]==old;m['words'][c-1]=new
 meta.write_text(json.dumps(arr,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 folder=root/f'data/ocr/pages/p{p:04}'
 manifest=json.loads((folder/'manifest.json').read_text(encoding='utf8'));manifest['words'][c-1]=new
 (folder/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 for name in ['cells_initial.jsonl','cells.jsonl']:
  records=[json.loads(s) for s in (folder/name).read_text(encoding='utf8').splitlines()]
  for r in records:
   if r['word_column']==c:assert r['headword_raw']==old;r['headword_raw']=new
  (folder/name).write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in records),encoding='utf8')
 with (folder/'headwords.csv').open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
 rows[c-1]['headword_raw']=new
 with (folder/'headwords.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 record=dict(pdf_page=p,word_column=c,old_value=old,new_value=new,reason='末轮放大页头独立核字；原印清楚，纠正初读汉字。',reviewer='agent:Codex-LB2',source_image=f'derived/ocr/p{p:04}/header-check.png')
 (root/f'data/ocr/{batch}_headword_revisions.jsonl').write_text(json.dumps(record,ensure_ascii=False)+'\n',encoding='utf8')
