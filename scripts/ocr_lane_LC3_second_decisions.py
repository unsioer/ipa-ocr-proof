# -*- coding: utf-8 -*-
import json,datetime
from pathlib import Path
p=Path('data/ocr/D434_437_review_decisions.json');d=json.loads(p.read_text(encoding='utf8'));d.update(review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),corrections=[],specific_issues=[],tone_needs_review=[])
for col in [2,4]:d['specific_issues'].append(dict(page=470,row=9,column=col,code='SOURCE_THREE_DIGIT_TONE',message='原印及二读均为213，忠实照录。'))
d['specific_issues'].append(dict(page=471,row=1,column=3,code='DENSE_EDGE_READING',message='两变体长串近右边框；整页与切片已检查，末音节细小字形编码保留待人工。'))
d['specific_issues'].append(dict(page=472,row=22,column=4,code='LOWER_MARK_SHAPE',message='末音节u下钩形暂记ų；与齿化/下横的字形对应仍待符号册确认。'))
d['corrections']=[]
Path('data/ocr/D446_449_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
