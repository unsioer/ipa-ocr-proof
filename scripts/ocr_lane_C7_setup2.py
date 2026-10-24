# -*- coding: utf-8 -*-
import json
from pathlib import Path
metas=[dict(pdf_page=n,printed_page=n-23,words=w,has_dialect_labels=l) for n,w,l in [(296,['坟地','粮仓','打场（打晒粮食的场子）','菜园'],False),(297,['篱笆','圈（牛圈）','鸡圈'],True),(298,['鸡窝（下蛋的）','鸡罩子（罩鸡笼）','鸡笼','鸟笼'],False),(299,['窝（鸟窝）','头帕（包头）','帽子'],True)]]
Path('data/ocr/C273_276_headwords.json').write_text(json.dumps(metas,ensure_ascii=False,indent=2),encoding='utf-8')

