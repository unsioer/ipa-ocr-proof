# -*- coding: utf-8 -*-
import json
from pathlib import Path
m=[dict(pdf_page=n,printed_page=n-23,words=w,has_dialect_labels=l) for n,w,l in [(324,['腊肉','菜（下饭菜）','菜汤','酒'],False),(325,['甜白酒','酒糟（酒渣）','酒粮（未烤的）'],True),(326,['酒药（酒曲）','茶','茶叶','糖'],False),(327,['白糖','红糖','丁丁糖'],True)]]
Path('data/ocr/C301_304_headwords.json').write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf8')
