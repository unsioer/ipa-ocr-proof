# coding:utf-8
import json
from pathlib import Path
ms=[dict(pdf_page=n,printed_page=n-23,words=w,has_dialect_labels=l) for n,w,l in [(244,['主人','客人','瞎子','结膜炎'],False),(245,['夜盲','白翳','聋子'],True),(246,['哑巴','疯子','跛子','驼子（驼背）'],False),(247,['麻子','木匠','石匠'],True)]]
Path('data/ocr/C221_224_headwords.json').write_text(json.dumps(ms,ensure_ascii=False),encoding='utf-8')
