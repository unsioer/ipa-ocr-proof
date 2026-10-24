# coding:utf-8
from pathlib import Path
import json,unicodedata,csv
R=Path(__file__).absolute().parents[1];batch='C357_360'
s=json.loads((R/f'reports/ocr/{batch}-summary.json').read_text(encoding='utf-8'))
allcells=[]
for ps in s['pages']:
 p=ps['pdf_page'];d=R/f'data/ocr/pages/p{p:04}'
 cells=[json.loads(x) for x in (d/'cells.jsonl').read_text(encoding='utf-8').splitlines()];reviews=[json.loads(x) for x in (d/'reviews.jsonl').read_text(encoding='utf-8').splitlines()]
 for c,r in zip(cells,reviews):
  if any(x['code']=='LEGACY_VOWEL_AND_FINE_MARKS' for x in c['issues']) or any(unicodedata.combining(x) for ch in c['agent_candidate'] if ch!='ç' for x in unicodedata.normalize('NFD',ch)):
   c['diacritic_status']=r['diacritic_status']='needs_review'
 ps['diacritic_needs_review']=sum(x['diacritic_status']=='needs_review' for x in cells)
 for fn,vals in [('cells.jsonl',cells),('reviews.jsonl',reviews)]: (d/fn).write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in vals),encoding='utf-8')
 m=json.loads((d/'manifest.json').read_text(encoding='utf-8'));m['summary']=ps;(d/'manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf-8');allcells.extend(cells)
(R/f'reports/ocr/{batch}-summary.json').write_text(json.dumps(s,ensure_ascii=False,indent=2),encoding='utf-8')
p=R/f'data/ocr/exports/batch-{batch}-status.csv'
with p.open(encoding='utf-8-sig',newline='') as f:fields=next(csv.reader(f))
with p.open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows([{k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v for k,v in c.items()} for c in allcells])
print(sum(x['diacritic_status']=='needs_review' for x in allcells))

