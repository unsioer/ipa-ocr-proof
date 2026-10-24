# -*- coding:utf-8 -*-
import json
from pathlib import Path
from datetime import datetime,timezone,timedelta
b='D726_729'
d=dict(reviewer='agent:Codex-LB16',review_date=datetime.now(timezone(timedelta(hours=8))).isoformat(),scope='Actual four source pages and overlays; all 16 seven-row sheets initial reading, independent TSV saved, all 16 sheets second visual reading for every cell tone/mark and edge; four separately enlarged headers inspected.',policies=dict(legacy_glyphs='ᴀɪɿʅʑʂʐɭɣɒɷωɬ',legacy_glyph_message='旧式字形或特殊边音形Unicode对应待符号册核对，保留候选不据音系统一。',combining_message='实际对图查看附标，微弱下横/下点/齿形及附着编码仍待人工或符号册。'),corrections=[dict(page=751,row=9,column=3,new='ts‘ei²¹³lɯ̠²¹',reason='二读尾元音为双竖相连ɯ带下横，初读拆为u+ɪ。')],specific_issues=[],tone_needs_review=[])
for p,r,c,msg in [(749,14,1,'中间c/ɕ样字形与ŋ的组合待符号册，原串保留。'),(750,3,3,'h顶可见波形标，暂用组合鼻化；位置和h异体字形需核。'),(751,17,3,'原格首音节调13，区别同页十/十一的21，忠实保留不改。'),(752,26,4,'原格t后直接ɣ形，未补s；与二十本格不同不自动统一。')]:d['specific_issues'].append(dict(page=p,row=r,column=c,code='SOURCE_GLYPH_CHECK',message=msg))
Path(f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
