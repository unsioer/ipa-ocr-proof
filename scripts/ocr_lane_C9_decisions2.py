# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime
b='C309_312';base=json.loads(Path('data/ocr/C301_304_review_decisions.json').read_text(encoding='utf8'))
d=dict(reviewer='agent:Codex-C9',review_date=datetime.now().astimezone().isoformat(),scope='Actual original four pages and overlays; all 16 seven-row sheets read; full TSV saved before all 16 sheets actually viewed a second time.',policies=base['policies'],corrections=[dict(page=332,row=20,column=2,new='ɑ⁵⁵t‘u²¹neŋ⁵⁵',reason='二读确认末鼻音为ŋ，初稿误录n；按原图末字右侧下伸笔形更正。')],specific_issues=[],tone_needs_review=[[333,7,3]])
for p,r,c,msg in [(333,7,3,'末p‘ɒ后原图未见上标调值，保留原串，不按邻格补调。'),(333,9,1,'首音节旧式带衬线竖形暂记ɪɪ，两基字形与编码须符号册核定。'),(333,27,1,'下部淡印，首音节per形暂录pɛr，字形与细小附标需人工复核。'),(333,28,2,'下部淡印，上标22暂按可见笔画保存，需人工复核。'),(332,12,4,'原印首音节34照录，待原印调串核定。'),(332,23,3,'原印首音节34照录，不能自动改35。'),(335,12,2,'原印首音节34照录，不能自动改33。')]:d['specific_issues'].append(dict(page=p,row=r,column=c,code='SOURCE_GLYPH_OR_TONE_CHECK',message=msg))
Path(f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
