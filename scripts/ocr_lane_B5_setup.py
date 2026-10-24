# coding: utf-8
import json
from pathlib import Path
m=[(248,['铁匠','银匠','长工','短工'],False),(249,['穷人','富人','地主（阶级）'],True),(250,['地主（土地主人）','官','军官','兵'],False),(251,['农民','商人','屠夫'],True)]
Path('data/ocr/C225_228_headwords.json').write_text(json.dumps([dict(pdf_page=p,printed_page=p-23,words=w,has_dialect_labels=l) for p,w,l in m],ensure_ascii=False,indent=2),encoding='utf-8')
