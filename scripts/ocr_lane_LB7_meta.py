# -*- coding:utf-8 -*-
import json
from pathlib import Path
rows=[(545,522,['挣脱','领（在家领小孩子）','打赤脚'],True),(546,523,['打扮','洗（衣）','涮（衣服）','涮（碗）'],False),(547,524,['晾（晾衣服）','晒（衣）','洗（手）'],True),(548,525,['洗（澡）','剃（头）','削（果皮）','削（树皮）'],False)]
Path('data/ocr/D522_525_headwords.json').write_text(json.dumps([dict(pdf_page=n,printed_page=p,words=w,has_dialect_labels=l) for n,p,w,l in rows],ensure_ascii=False,indent=2),encoding='utf8')
