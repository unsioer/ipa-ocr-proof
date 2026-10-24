# -*- coding: utf-8 -*-
import csv
from pathlib import Path
p=Path('data/ocr/C093_096_visual_initial_rows.txt'); lines=p.read_text(encoding='utf-8-sig').splitlines();rows=[s.split('|') for s in lines if s.strip()]
assert len(rows)==112 and all(len(r)==6 for r in rows)
assert len({(r[0],r[1]) for r in rows})==112
with Path('data/ocr/C093_096_visual_readings.tsv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter='\t');w.writerow(['pdf_page','dialect_id','c1','c2','c3','c4']);w.writerows(rows)
print('Preserved initial visual rows',len(rows))
