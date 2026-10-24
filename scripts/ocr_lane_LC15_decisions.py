# coding:utf-8
import json
from pathlib import Path
from datetime import datetime,timezone,timedelta
p=Path('data/ocr/D678_681_review_decisions.json');d=json.loads(p.read_text(encoding='utf8'));d.update(reviewer='agent:Codex-LC15',review_date=datetime.now(timezone(timedelta(hours=8))).isoformat(),corrections=[dict(page=713,row=28,column=2,new='ts‘uaŋ⁵⁵',reason='二读确认a为常规a形，初读误作ɑ。'),dict(page=716,row=13,column=3,new='pɷ³³',reason='二读确认旧式圆唇元音为ɷ形，保留编码疑点。')]);d['corrections']=d['corrections'][:1]
d['specific_issues']=[dict(page=713,row=9,column=c,code='SOURCE_THREE_DIGIT_TONE',message='原印213照录。') for c in [1,2]]+[dict(page=715,row=3,column=2,code='SOURCE_SINGLE_TONE',message='原图可见单个上标3，照录并待复核。'),dict(page=716,row=4,column=3,code='LEGACY_SEQUENCE_CHECK',message='t后弯钩/送气位置串编码待人工确认，保留视觉候选。')];d['tone_needs_review']=[[715,3,2]]
Path('data/ocr/D690_693_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
