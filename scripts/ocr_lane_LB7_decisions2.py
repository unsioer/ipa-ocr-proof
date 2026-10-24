# -*- coding:utf-8 -*-
import json
from pathlib import Path
from datetime import datetime,timezone,timedelta
p=Path('data/ocr/D522_525_review_decisions.json')
d=dict(reviewer='agent:Codex-LB7',review_date=datetime.now(timezone(timedelta(hours=8))).isoformat(),scope='实际查看4张原页、4张覆盖图、全部16张七行review初读，独立TSV落盘后再次查看全部16张review；页头另放大，另核4张疑难局部。逐格查调值/附标/空白/边缘，旧式编码及原印疑点留待人工。',policies=dict(legacy_glyphs='ɦɣᴀɒɪɿʅʂʐʑɭωɷᴇɬʉɖɳʈʌ',legacy_glyph_message='旧式字形暂拟Unicode，仍待符号册/人工；不凭音系补字。',combining_message='可见下横、下点、鼻化等附标已对图，编码对应仍待符号册/人工；原串保留。'),corrections=[],specific_issues=[],tone_needs_review=[[546,13,3],[546,13,4]])
for col in [3,4]:
 d['corrections'].append(dict(page=548,row=4,column=col,new='ɳɖʈ‘ɑ̠²¹',reason='二读另放大，首字n形带下卷尾，初稿ŋ改暂拟ɳ；后接卷尾d/t形仍待符号册，不凭音系补字。'))
 d['specific_issues'].append(dict(page=548,row=4,column=col,code='LEGACY_GLYPH_CHECK',message='卷尾鼻音与d/t簇字形清楚但编码未定，ɳɖʈ为暂拟，不作为最终忠实层。'))
d['corrections'].append(dict(page=548,row=23,column=2,new='p‘u̠³³',reason='原印phu下横；依用户已授权送气编码约定明确p后送气h转U+2018，初稿phu保留。'))
for row,col in [(13,3),(13,4)]:d['specific_issues'].append(dict(page=546,row=row,column=col,code='SOURCE_TONE_ABSENT',message='原印lɯ后接基线Λ形，无上标数字；保留原貌，不补调值，基线字形及调值表示待人工。'))
for page,row,col in [(547,9,1),(548,9,2),(548,9,3),(548,9,4)]:d['specific_issues'].append(dict(page=page,row=row,column=col,code='SOURCE_THREE_DIGIT_TONE',message='原印213照录，不压缩。'))
for page,row,col,msg in [(548,25,1,'第二音节原印tɕ后送气符直接接33，未见元音，不按同列邻行补i。'),(548,27,2,'原印调值31照录，不按邻行21更改。'),(548,14,2,'原印s后先53再i33，上标序位保留。'),(545,13,1,'末两音节衬线I形与上标1紧邻，暂拟ɪ，仍待高质量原件核字。')]:d['specific_issues'].append(dict(page=page,row=row,column=col,code='SOURCE_PRINT_CHECK',message=msg))
p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
