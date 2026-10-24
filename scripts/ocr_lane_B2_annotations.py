# coding: utf-8
import json,csv
from pathlib import Path
ROOT=Path(__file__).absolute().parents[1]
folder=ROOT/'data/ocr/pages/p0158'
for name in ['cells.jsonl','reviews.jsonl']:
    rows=[json.loads(s) for s in (folder/name).read_text(encoding='utf-8').splitlines()]
    for r in rows:
        if r['record_id']=='yndy2016-p0158-t01-r15-c03':
            r['diacritic_status']='needs_review'
            r['source_annotations']=[dict(type='under_arc',location='below final syllable er',encoding_status='needs_review',note='Visible arc below the final syllable; scope and Unicode unresolved.')]
    (folder/name).write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows),encoding='utf-8')
m=json.loads((folder/'manifest.json').read_text(encoding='utf-8'));m['summary']['diacritic_needs_review']=48
(folder/'manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=ROOT/'reports/ocr/C133_136-summary.json'; s=json.loads(p.read_text(encoding='utf-8'));s['pages'][2]['diacritic_needs_review']=48;p.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=ROOT/'data/ocr/exports/batch-C133_136-status.csv'
with p.open(encoding='utf-8-sig',newline='') as f: reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
for r in rows:
    if r['record_id']=='yndy2016-p0158-t01-r15-c03':r['diacritic_status']='needs_review'
with p.open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
