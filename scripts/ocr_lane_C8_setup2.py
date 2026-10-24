# -*- coding: utf-8 -*-
import json
from pathlib import Path
m=[dict(pdf_page=n,printed_page=n-23,words=w,has_dialect_labels=l) for n,w,l in [(316,['米汤','小麦面','燕麦面','玉米面'],False),(317,['荞粑（蒸的）','食物','食品'],True),(318,['饭','早饭','午饭','晚饭'],False),(319,['宵夜','粥','锅巴'],True)]]
Path('data/ocr/C293_296_headwords.json').write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf8')
