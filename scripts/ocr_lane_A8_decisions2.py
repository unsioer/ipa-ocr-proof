# coding: utf-8
import json,datetime
from pathlib import Path
batch='C305_308'
d=json.loads(Path('data/ocr/C297_300_review_decisions.json').read_text(encoding='utf-8'))
d['review_date']=datetime.datetime.now().astimezone().isoformat()
d['corrections']=[dict(page=330,row=3,column=1,new='xe̱⁵⁵ ɬe̱³³',reason='二读元音为e样而非ɛ，保留下横待核。'),dict(page=330,row=3,column=2,new='xe̱⁵⁵ ɬe̱³³ ndz‘u²¹',reason='二读与同页第一列一样，元音e样，初读ɛ调整。')]
d['specific_issues']=[dict(page=p,row=r,column=c,code='LEGACY_E',message='原印小型大写E样元音暂记ᴇ，待符号册核定。') for p,r,c in [(328,28,1),(328,28,2),(328,28,4),(329,28,1)]]
d['specific_issues'] += [dict(page=p,row=r,column=c,code='LEGACY_OMEGA',message='原印omega样元音暂记ɷ，Unicode待核。') for p,r,c in [(328,13,3),(330,13,2),(330,21,4),(331,21,2)]]
d['specific_issues'] += [dict(page=329,row=8,column=3,code='SOURCE_UNUSUAL_SEQUENCE',message='末音节原印tsb样串；保留初读，具体末字形/元音编码待人工确认。'),dict(page=330,row=15,column=3,code='SOURCE_NO_VOWEL',message='末音节原印t送气后即55，未见元音；照录，不据邻格补字。'),dict(page=328,row=23,column=3,code='LONG_READING_CHECK',message='长串及35调值已二读，保留原貌。')]
d['tone_needs_review']=[]
Path(f'data/ocr/{batch}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
