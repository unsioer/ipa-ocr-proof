# coding:utf-8
import json,csv
from pathlib import Path
R=Path(__file__).absolute().parents[1];batch='C349_352';p=372;d=R/f'data/ocr/pages/p{p:04}'
for fn in ['cells_initial.jsonl','cells.jsonl']:
 vals=[json.loads(x) for x in (d/fn).read_text(encoding='utf-8').splitlines()]
 for x in vals:
  if x['word_column']==1:x['headword_raw']='篦子'
 (d/fn).write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in vals),encoding='utf-8')
m=json.loads((d/'manifest.json').read_text(encoding='utf-8'));m['words'][0]='篦子';m['headword_revision']={'old':'筷子','new':'篦子','reason':'头词局部放大逐字核实，原图左字竹头下比/白结构。','reviewer':'agent:Codex-B9','evidence':'derived/ocr/p0372/source.png'};(d/'manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf-8')
pth=R/f'data/ocr/{batch}_metadata.json';met=json.loads(pth.read_text(encoding='utf-8'));met[0]['words'][0]='篦子';pth.write_text(json.dumps(met,ensure_ascii=False),encoding='utf-8')
for path,col in [(d/'headwords.csv','headword_raw'),(R/f'data/ocr/exports/batch-{batch}.csv','词汇'),(R/f'data/ocr/exports/batch-{batch}-status.csv','headword_raw')]:
 with path.open(encoding='utf-8-sig',newline='') as f:w=csv.DictReader(f);fields=w.fieldnames;rows=list(w)
 for x in rows:
  if x.get('book_entry_id',x.get('编号'))=='349-1':x[col]='篦子'
 with path.open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
(R/f'data/ocr/{batch}_headword_revision.json').write_text(json.dumps(m['headword_revision'],ensure_ascii=False,indent=2),encoding='utf-8')
