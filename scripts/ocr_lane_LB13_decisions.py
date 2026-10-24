# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime,timezone,timedelta
b='D662_665'
old=json.loads(Path('data/ocr/D654_657_review_decisions.json').read_text(encoding='utf8'))
d=dict(reviewer='agent:Codex-LB13',review_date=datetime.now(timezone(timedelta(hours=8))).isoformat(),scope='Actual source pages and all 4 overlay images checked; all 16 seven-row review sheets read initially, TSV saved, then all 16 independently re-opened for second multimodal inspection. Headers separately enlarged. Human verification 0.',policies=old['policies'],corrections=[dict(page=688,row=21,column=1,new='dz̪ʌ³³ɣɣ³³',reason='二读确认dz下方齿化形，补记附标且待编码复核。')],specific_issues=[dict(page=685,row=13,column=3,code='SOURCE_SINGLE_TONE',message='中间puɯ后原印单3，忠实保留，不补调值数字。'),dict(page=685,row=17,column=1,code='SOURCE_TONE_34',message='原图调值34清楚，保留而不按常见调值改为33。'),dict(page=688,row=20,column=2,code='SOURCE_TONE_12',message='本格原图tia后12，与相邻远近栏21不同，各按本格保留。'),dict(page=688,row=12,column=2,code='SOURCE_REPETITION',message='近栏原图为vi13而远近栏ni13，保留源差异，不语义纠错。'),dict(page=687,row=4,column=2,code='LEGACY_RETROFLEX_SHAPE',message='d后下弯字形暂记ʅ，是否为附标/独立字母待符号册确认。')],tone_needs_review=[[685,13,3],[685,17,1],[688,20,2]])
d['corrections']=[]
Path(f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
