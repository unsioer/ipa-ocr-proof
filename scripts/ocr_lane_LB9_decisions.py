# -*- coding: utf-8 -*-
from pathlib import Path
import json,datetime
pol=json.loads(Path('data/ocr/D550_553_review_decisions.json').read_text(encoding='utf8'))['policies']
issues=[dict(page=582,row=7,column=1,code='SOURCE_TONE_CHECK',message='原印51照录，未按预期调值替换。'),dict(page=583,row=9,column=3,code='SOURCE_THREE_DIGIT_TONE',message='两个213原印照录，鼻化及下横线附着待人工。')]
issues += [dict(page=584,row=9,column=k,code='SOURCE_THREE_DIGIT_TONE',message='原印213照录，未改成两位调值。') for k in [2,3,4]]
d=dict(reviewer='agent:Codex-LB9',review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),scope='Actual four source pages, enlarged headers and four overlays checked; all 16 seven-row review sheets first read, independent TSV saved, then all 16 review sheets independently viewed again for every tone, mark, source blank and long string.',policies=pol,corrections=[dict(page=581,row=1,column=3,new='ʔᴀ⁵⁵ŋg‘o̠³³ko̠³³',reason='二读补记o下方短横，原始初读保留。')],specific_issues=issues,tone_needs_review=[[582,7,1]])
Path('data/ocr/D558_561_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
