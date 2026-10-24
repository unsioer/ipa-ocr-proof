# -*- coding: utf-8 -*-
from pathlib import Path
import json,datetime
pol=json.loads(Path('data/ocr/D558_561_review_decisions.json').read_text(encoding='utf8'))['policies']
issues=[]
for n,r,c in [(593,9,1),(594,9,4),(595,9,1),(595,9,2),(595,9,3),(596,9,3)]:
 issues.append(dict(page=n,row=r,column=c,code='SOURCE_THREE_DIGIT_TONE',message='原印213照录，未按音系改写；附标仍单独待核。'))
for n,r,c in [(594,7,3),(595,7,1),(596,7,2)]:
 issues.append(dict(page=n,row=r,column=c,code='SOURCE_TONE_CHECK',message='原印51照录，暂待人工复核。'))
issues.append(dict(page=596,row=9,column=4,code='SOURCE_LONG_READING_CHECK',message='t‘iᴀso串按原印相连保留，音节分界未推补。'))
cor=[dict(page=593,row=3,column=1,new='ᴀ²¹dzε̠³³ŋɒ²¹',reason='二读补记dzε后ε下横线，初读原串保留。')]
d=dict(reviewer='agent:Codex-LB9',review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),scope='Actual four source pages, enlarged headers and four overlays checked; all 16 seven-row review sheets first read, independent TSV saved, then all 16 review sheets independently viewed again for every tone, mark, source blank and long string.',policies=pol,corrections=cor,specific_issues=issues,tone_needs_review=[[594,7,3],[595,7,1],[596,7,2]])
Path('data/ocr/D570_573_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
