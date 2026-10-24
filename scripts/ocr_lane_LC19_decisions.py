# -*- coding: utf-8 -*-
import json,csv,datetime
from pathlib import Path
from PIL import Image
b='D774_777'; p=Path('data/ocr')
rows=list(csv.DictReader((p/f'{b}_visual_readings.tsv').open(encoding='utf8'),delimiter='\t'))
corr=[dict(page=797,row=26,column=3,new='n̩i²¹',reason='二读确认声母为n带下标形而非ŋ；编码仍待核。'),dict(page=800,row=19,column=4,new='tɑ³³li⁵⁵',reason='二读确认首元音ɑ，初稿已同值')]
corr=corr[:1]
issues=[dict(page=800,row=9,column=1,code='SOURCE_THREE_DIGIT_TONE',message='原印上标213照录，不按音系更正。'),dict(page=800,row=23,column=4,code='SOURCE_TONE_34',message='原印末调34照录，保留排印疑点。')]
d=dict(reviewer='agent:Codex-LC19',review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),scope='原始嵌图、整页overlay、全部四张7行切片初读后独立全片二读；页头放大确认，逐格检查调值、附标、空白及28行关联。',policies=dict(legacy_glyphs='ᴀɪɒɣʑʂʅɕəεɔɯʉ',legacy_glyph_message='原书旧式字形与Unicode映射暂存，需符号册或人工裁决。',combining_message='已对图检查附标形及位置；具体编码和细小下附标仍需人工核查。'),corrections=corr,specific_issues=issues,tone_needs_review=[[800,23,4]])
(p/f'{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
for n in range(797,801):
 im=Image.open(f'derived/ocr/p{n:04}/source.png');im.crop((0,100,im.width,215)).resize((im.width*2,230)).save(f'derived/ocr/p{n:04}/header.png')
