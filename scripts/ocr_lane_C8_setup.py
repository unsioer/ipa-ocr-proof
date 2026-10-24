# -*- coding: utf-8 -*-
import json
from pathlib import Path
m=[dict(pdf_page=n,printed_page=n-23,words=w,has_dialect_labels=l) for n,w,l in [(308,['草鞋','鞋样','鞋帮','鞋底'],False),(309,['鞋带','袜子','被子'],True),(310,['被里','被面','垫毡（毡子）','棉絮'],False),(311,['席子','草席','凉席（滑席）'],True)]]
Path('data/ocr/C285_288_headwords.json').write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf8')
