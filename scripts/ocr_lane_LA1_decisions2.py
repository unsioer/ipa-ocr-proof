# -*- coding: utf-8 -*-
import json,datetime
from pathlib import Path
d=json.loads(Path('data/ocr/D378_381_review_decisions.json').read_text(encoding='utf-8'))
d.update(review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),corrections=[],specific_issues=[],tone_needs_review=[[421,1,1]])
d['policies']['legacy_glyphs']+='ʏ'
for p,r,c,msg in [(421,1,1,'首读调值仅可见单数字2，保留原印，不推补21；第二读为21。'),(421,20,2,'鼻化波浪可见，预组合编码õ只作候选；精确编码仍待核。'),(423,16,2,'首符号为带衬线I形，后接ø，暂以ɪø保留，编码待符号册。'),(424,11,3,'原印调值12清楚，照录，不改相邻栏21。'),(424,2,4,'五音节长串及细下横逐节二读；旧式字形候选保留未决。')]:d['specific_issues'].append(dict(page=p,row=r,column=c,code='SOURCE_GLYPH_OR_TONE_CHECK',message=msg))
for p,r,c,new,why in [(421,7,2,'n̩³³','二读为n下点形成音节标记，初读下横候选修为n̩；确切附标Unicode仍待核。'),(424,13,3,'ɕɪ³³','无修订')]:
 if why!='无修订':d['corrections'].append(dict(page=p,row=r,column=c,new=new,reason=why))
d['corrections'].append(dict(page=421,row=20,column=2,new='ʔõ²¹',reason='二读明确o上波浪鼻化，以基字加组合标显式记录；原初读预组合õ保留，不全局规范化。'))
Path('data/ocr/D398_401_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
