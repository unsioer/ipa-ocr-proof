# -*- coding:utf-8 -*-
import json
from pathlib import Path
from datetime import datetime,timezone,timedelta
b='D714_717'
d=dict(reviewer='agent:Codex-LB16',review_date=datetime.now(timezone(timedelta(hours=8))).isoformat(),scope='Actual four original source pages, overlays and all 16 seven-row review sheets initial read; independent TSV preserved, all 16 sheets viewed again for tones, marks, blanks and edges; four enlarged headers checked.',policies=dict(legacy_glyphs='ᴀɪɿʅʑʂʐɭɣɒɷω',legacy_glyph_message='旧式字形Unicode对应仍待符号册或人工裁定，不凭音系推改。',combining_message='附标已实际对图，编码与微弱下标附着仍待人工或符号册裁定。'),corrections=[dict(page=740,row=7,column=1,new='pɯ̠³³',reason='二读原图为一个双竖ɯ字形带下横，初读多拆出u。')],specific_issues=[],tone_needs_review=[])
for p,r,c,msg in [(738,16,4,'原格尾ʅ形上弯钩与21之间的接笔仍待符号册，暂以ʅ保存。'),(740,24,4,'原印k后55前未见清楚元音，照录k⁵⁵不补字。'),(739,19,1,'u下方弧形附标暂以032C保存，与常见下横有别，须核对编码。'),(739,20,1,'u下方弧形附标暂以032C保存，编码待核。')]: d['specific_issues'].append(dict(page=p,row=r,column=c,code='SOURCE_GLYPH_CHECK',message=msg))
Path(f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
