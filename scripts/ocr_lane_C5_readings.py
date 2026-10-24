# -*- coding: utf-8 -*-
from pathlib import Path
import csv
R=Path(__file__).absolute().parents[1]
def save(batch,data):
 p=R/f'data/ocr/{batch}_visual_readings.tsv'
 old=list(csv.DictReader(p.open(encoding='utf-8'),delimiter='\t')) if p.exists() else []
 for page,txt in data.items():
  rows=txt.strip('\n').splitlines();assert len(rows)==28,(page,len(rows))
  for i,line in enumerate(rows,1):
   cols=line.split('|');old.append(dict(pdf_page=page,dialect_id=f'{i:02}',**{f'c{j}':v for j,v in enumerate(cols,1)}))
 with p.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=['pdf_page','dialect_id','c1','c2','c3','c4'],delimiter='\t');w.writeheader();w.writerows(old)
