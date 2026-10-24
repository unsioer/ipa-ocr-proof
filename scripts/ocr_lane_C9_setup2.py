# -*- coding: utf-8 -*-
import json
from pathlib import Path
m=[dict(pdf_page=n,printed_page=n-23,words=w,has_dialect_labels=l) for n,w,l in [(332,['刀刃','刀背','刀鞘','刀把'],False),(333,['镰刀','锄头','板锄'],True),(334,['条锄','钉耙','犁','犁弯（犁上套千斤处）'],False),(335,['犁铧','犁板','犁箭（犁上架犁板那根）'],True)]]
Path('data/ocr/C309_312_headwords.json').write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf8')
