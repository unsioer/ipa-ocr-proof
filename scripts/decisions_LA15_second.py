# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime
p=Path('data/ocr/D782_785_review_decisions.json')
d=json.loads(Path('data/ocr/D770_773_review_decisions.json').read_text(encoding='utf8'))
d.update(review_date=datetime.now().astimezone().isoformat(timespec='seconds'),corrections=[dict(page=808,row=23,column=3,new='ɕi²¹n̥ɤ³⁴',reason='二读小圈位于n下方，修正初读ŋ及圈位置。'),dict(page=805,row=24,column=1,new='nʌ²¹dʑi³³dʑe³³',reason='二读确认dz的下卷笔画，初读与源暂记相同。')],specific_issues=[],tone_needs_review=[[805,6,2]])
d['corrections']=d['corrections'][:1]
for page,row,col,code,msg in [(805,6,2,'SOURCE_UNTONED_SEGMENT','末dy后未见上标调值，原样保留，不据邻格补调。'),(805,11,1,'SMALL_PRINT_LONG_READING','本行字号显著小于邻行；长串和或均保留，附标及衬线元音仍需人工。'),(805,11,2,'SMALL_PRINT_LONG_READING','小字号长串调值已逐项二读；舌尖元音编码未定。'),(805,11,3,'SMALL_PRINT_LONG_READING','小字号多读长串保留，细微附标仍需人工。'),(807,1,2,'SOURCE_ASPIRATION_ABSENCE','本格首音节未见邻格送气撇号，保留无送气初读，待人工。'),(807,4,2,'SOURCE_CONSONANT_TONE','原图dz后直接33，未补元音。')]:
 d['specific_issues'].append(dict(page=page,row=row,column=col,code=code,message=msg))
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
