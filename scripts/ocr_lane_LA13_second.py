# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime
d=json.loads(Path('data/ocr/D722_725_review_decisions.json').read_text(encoding='utf8'))
d['review_date']=datetime.now().astimezone().isoformat()
c=[(753,13,1,'sω³³ts‘ɯ³³','二读保持ω形，无更改'),(753,16,2,'xu²¹tɑ‘i⁵⁵','二读保持送气位于ɑ后异常顺序，无更改'),(754,28,1,'ʔṇ²¹mɑ⁵⁵','二读鼻音下为点形非平横。'),(756,23,4,'n̥a³⁵t‘i³³','二读下圈位于n下，修正附着对象。'),(755,12,3,'dᴀ²¹bε̠³³','二读下横在ε下，原稿相同。')]
d['corrections']=[dict(page=p,row=r,column=k,new=v,reason=t) for p,r,k,v,t in c if '无更改' not in t and '原稿相同' not in t]
d['specific_issues']=[dict(page=753,row=16,column=2,code='SOURCE_ASPIRATION_POSITION',message='原印送气撇号位于ɑ后，保留不按声母规则移动，待人工。'),dict(page=756,row=28,column=3,code='SOURCE_ONSET_CHECK',message='原格首音节见k与卷舌擦音组合，照录kʂ，不照邻格改ts。')]
d['tone_needs_review']=[]
Path('data/ocr/D730_733_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
