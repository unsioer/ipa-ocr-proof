# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime, timezone, timedelta
d=dict(reviewer='agent:Codex-LC1',review_date=datetime.now(timezone(timedelta(hours=8))).isoformat(),scope='Actual four original pages, four overlays and all 16 seven-row sheets first read; initial TSV saved before actual second viewing of all 16 sheets, checking each tone, fine marks, alternatives and blanks.',policies=dict(legacy_glyphs='ᴀɪɒɛʅɿʑʂɣʉɬʐɴɷ',legacy_glyph_message='旧式字形暂编码，对应待符号册或人工裁决，不据音系补写。',combining_message='下横、下点等实际二读，编码及附着仍保留人工核查。'),corrections=[dict(page=411,row=1,column=1,new='tɕ‘ɣ̠⁵⁵',reason='二读确认元音底部有细下横，初读漏录。')],specific_issues=[],tone_needs_review=[[410,9,2],[410,16,3],[412,5,2]])
for n,r,c,msg in [(410,9,2,'原书三位调123照录；不按常见213改写。'),(410,16,3,'原书调值12照录，暂不按21改写。'),(412,5,2,'原书55与字母同基线，保持ASCII数字ta55，非上标调值。'),(411,9,3,'三位调213照录。'),(412,9,3,'两音节213/213照录。'),(412,17,1,'末u下有短波形，暂编码U+0330，确切附标需人工。'),(412,21,2,'h后旧式元音带上波浪，暂鼻化候选，需符号册。')]:
 d['specific_issues'].append(dict(page=n,row=r,column=c,code='SOURCE_TONE_OR_MARK_CHECK',message=msg))
Path('data/ocr/D386_389_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
