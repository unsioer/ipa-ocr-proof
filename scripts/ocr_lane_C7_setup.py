# -*- coding: utf-8 -*-
import json
from pathlib import Path
metas=[dict(pdf_page=n,printed_page=n-23,words=w,has_dialect_labels=l) for n,w,l in [(288,['柱子','椽子','门','门槛'],False),(289,['门闩','门枢','门板'],True),(290,['门扣（铁制的搭扣）','大门','土基','土基模子'],False),(291,['瓦','瓦窑','木板'],True)]]
Path('data/ocr/C265_268_headwords.json').write_text(json.dumps(metas,ensure_ascii=False,indent=2),encoding='utf-8')
