# -*- coding: utf-8 -*-
import json
from pathlib import Path
p=Path('data/ocr/C285_288_review_decisions.json');d=json.loads(p.read_text(encoding='utf8'))
d['corrections'] += [dict(page=308,row=1,column=4,new='tɕ‘e̠⁵⁵ ne̠³³ t‘ɔ²¹',reason='主代理提示后独立重看5倍原格裁图，e及ne均有与字身分离的短下横；初读遗漏，补U+0320，下横编码仍待符号册。'),dict(page=308,row=1,column=2,new='tɕ‘e̠⁵⁵ ne̠³³ ʑᴀ̠⁵⁵；tɕ‘e⁵⁵ne̠³³kɣ̠²¹',reason='5倍原格补看，ᴀ与末ɣ下短横清楚；第二变体e未见独立下横，不凭邻格补。第二ne下小标形状保留待核。')]
d['specific_issues'].append(dict(page=308,row=1,column=2,code='LOWER_MARK_SHAPE',message='第二变体ne下小标似双短划，现暂以下横表示但精确类别未定；第二变体首e未见清晰独立下标。'))
p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
