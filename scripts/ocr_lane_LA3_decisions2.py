# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime,timezone,timedelta
b='D438_441'
d=json.loads(Path('data/ocr/D426_429_review_decisions.json').read_text(encoding='utf8'))
d.update(review_date=datetime.now(timezone(timedelta(hours=8))).isoformat(),corrections=[],specific_issues=[],tone_needs_review=[[464,4,3]])
for p,r,c,v,why in [(462,24,2,'dɣ̱³³','二读可见元音下横，补初读漏附标。'),(463,2,1,'ɦɣ̱⁵⁵','二读可见元音下横，补初读漏附标。'),(463,15,3,'z̪i²¹z̪e̱²¹gə²¹','二读中音节e下横可见，保留初稿并补附标。')]:d['corrections'].append(dict(page=p,row=r,column=c,new=v,reason=why))
for p,r,c,msg in [(464,4,3,'原格tsɪ后未见调值；保留无调原串，不从相邻格补33。'),(462,2,1,'问号形声母暂ʔ，精确原书字形编码待符号册。'),(463,7,3,'长串首问号形声母暂ʔ，保留字形对应疑点。'),(464,9,1,'原印三位调值213照录。'),(464,9,2,'原印三位调值213照录。')]:d['specific_issues'].append(dict(page=p,row=r,column=c,code='SOURCE_GLYPH_OR_TONE_CHECK',message=msg))
Path(f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
