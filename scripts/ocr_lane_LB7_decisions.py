# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime,timezone,timedelta
p=Path('data/ocr/D510_513_review_decisions.json')
d=dict(reviewer='agent:Codex-LB7',review_date=datetime.now(timezone(timedelta(hours=8))).isoformat(),scope='实际查看4张原页、4张覆盖图及全部16张七行review初读；独立TSV落盘后再次实际查看全部16张review，另放大核对页头。逐格检查调值、附标、空白、多读与边缘，旧式编码仍待人工。',policies=dict(legacy_glyphs='ɦɣᴀɒɪɿʅʂʐʑɭωɷᴇ',legacy_glyph_message='原书旧式字形暂拟Unicode，仍待符号册/人工核对；不凭音系补字。',combining_message='可见下横、下点、鼻化等附标已对图，编码对应仍待符号册/人工；原串保留。'),corrections=[],specific_issues=[],tone_needs_review=[])
for page,row,col,code,msg in [(534,9,2,'SOURCE_THREE_DIGIT_TONE','原印首音节213照录。'),(536,9,4,'SOURCE_THREE_DIGIT_TONE','原印213照录，不压缩为两位。'),(536,20,3,'SOURCE_TONE_CHECK','原印12照录，异于常见21，仍待人工确认出版物及记音体系。'),(534,16,2,'GLYPH_ENCODING_CHECK','首字似问号形声门塞音，暂拟ʔ；不是agent疑问，编码待人工。'),(535,23,2,'GLYPH_ENCODING_CHECK','首字直竖双横形暂拟ɬ，原图可见但编码待符号册裁决。'),(535,26,1,'LEGACY_GLYPH_CHECK','两枚gamma形连续排印暂拟ɣɣ，不因重复而删字。'),(535,25,2,'LONG_READING_CHECK','原印三种读法由两个或字分隔，全部保留。')]:d['specific_issues'].append(dict(page=page,row=row,column=col,code=code,message=msg))
d['tone_needs_review']=[[536,20,3]]
p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
