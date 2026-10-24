# -*- coding: utf-8 -*-
from pathlib import Path
import json,datetime
p=Path('scripts/finalize_lane_A.py');s=p.read_text(encoding='utf-8')
s=s.replace("marks = [c for c in value if unicodedata.combining(c)]","marks = [m for ch in value if ch != 'ç' for m in unicodedata.normalize('NFD', ch) if unicodedata.combining(m)]")
Path('scripts/ocr_lane_C7_finalize.py').write_text(s,encoding='utf-8')
d=dict(reviewer='agent:Codex-C7',review_date=datetime.datetime.now().astimezone().isoformat(),scope='实际原页、overlay及全部四张七行图初读；初稿保存后再次逐格查看全部四张行图，检查调值、附标、空白与边界。',policies=dict(legacy_glyphs='ᴀᴇɿɤɒɯʑʐʂɦɕ',legacy_glyph_message='原书旧式基字的Unicode对应暂收，需符号册/人工裁决；不依音系改字。',combining_message='可见下横、下圈或鼻化附标已对图；具体字形编码及附着仍需人工审定。'),corrections=[dict(page=289,row=9,column=1,new='hɛ̠̃²¹³gu̠²¹çiᴀo³³',reason='二读见独立带下钩c字母，暂记ç而非初读ɕ；其编码仍保留疑点。'),dict(page=291,row=12,column=3,new='çi¹³ tɛ̠²¹',reason='二读独立字母为下钩c，改暂记ç；不把ç作为组合附标。'),dict(page=291,row=25,column=3,new='çi̠³³p‘ɤ²¹',reason='二读字母见下钩c，保留元音下横，改暂记ç。'),dict(page=291,row=26,column=3,new='çi̠³³p‘e²¹',reason='二读字母见下钩c，保留元音下横，改暂记ç。'),dict(page=291,row=27,column=3,new='çi̠³³p‘ie²¹',reason='二读字母见下钩c，保留元音下横，改暂记ç。')],specific_issues=[])
for page,row,col,msg in [(288,21,1,'第二音节旧式卷曲元音暂记ɿ，字母与辅音下钩需符号册裁决。'),(289,8,1,'原格t后有横杠/侧音形，暂记tɬ，具体字母待人工。'),(290,11,4,'首组鼻音下圈及后接元音形不够清楚，暂收n̥ɑ，需人工对图。'),(291,21,2,'末音节旧式舌尖元音暂记ɿ，需符号册确认。'),(289,9,1,'独立下钩c暂记ç，辅音字母身份待符号册。'),(291,12,3,'独立下钩c暂记ç，需符号册确认。'),(291,25,3,'独立下钩c暂记ç，需符号册确认。'),(291,26,3,'独立下钩c暂记ç，需符号册确认。'),(291,27,3,'独立下钩c暂记ç，需符号册确认。')]:
 d['specific_issues'].append(dict(page=page,row=row,column=col,code='SOURCE_GLYPH_REVIEW',message=msg))
Path('data/ocr/C265_268_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
