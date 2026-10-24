# coding:utf-8
import json
from pathlib import Path
from datetime import datetime,timezone,timedelta
p=Path('data/ocr/D690_693_review_decisions.json');d=json.loads(p.read_text(encoding='utf8'));d['review_date']=datetime.now(timezone(timedelta(hours=8))).isoformat();d['corrections']=[dict(page=724,row=28,column=3,new='ᴇ̃³³di²¹hi³³',reason='二读确认鼻化元音为小型大写E形，初读ɛ形不符；编码仍待符号册。')]
d['specific_issues']=[dict(page=721,row=9,column=c,code='SOURCE_THREE_DIGIT_TONE',message='原印213照录。') for c in [2,3]]+[dict(page=722,row=9,column=1,code='SOURCE_THREE_DIGIT_TONE',message='原印213照录。'),dict(page=721,row=13,column=1,code='SOURCE_SINGLE_TONE',message='首音节原印单个上标5，照录待核。'),dict(page=724,row=28,column=3,code='LEGACY_GLYPH_CHECK',message='带鼻化小型大写E形Unicode暂记ᴇ，待符号册裁定。')]+[dict(page=723,row=9,column=c,code='SOURCE_THREE_DIGIT_TONE',message='原印213照录。') for c in [2,3]]
d['tone_needs_review']=[[721,13,1]]
Path('data/ocr/D698_701_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
