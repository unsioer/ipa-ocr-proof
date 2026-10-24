# -*- coding: utf-8 -*-
import json
from pathlib import Path
meta=[dict(pdf_page=336,printed_page=313,words=['耙','耙齿','打谷桶（盆）','连枷'],has_dialect_labels=False),dict(pdf_page=337,printed_page=314,words=['禾叉','粪箕','撮箕'],has_dialect_labels=True),dict(pdf_page=338,printed_page=315,words=['牛轭','牛弯担','铁链（铁制）','木槌'],has_dialect_labels=False),dict(pdf_page=339,printed_page=316,words=['千斤扣（犁地用）','锯子','推刨'],has_dialect_labels=True)]
Path('data/ocr/C313_316_headwords.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8')
