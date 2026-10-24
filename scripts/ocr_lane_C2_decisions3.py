# -*- coding: utf-8 -*-
import json
from pathlib import Path
R=Path(__file__).absolute().parents[1];B='C149_152';p=R/f'data/ocr/{B}_visual_readings.tsv';p.write_text(p.read_text(encoding='utf-8-sig'),encoding='utf-8')
d=json.loads((R/'data/ocr/C137_140_review_decisions.json').read_text(encoding='utf-8'));d.update(scope='实际view_image查看PDF172–175四原始嵌图、四overlay及全部16张7行review；初读TSV保存后再view_image全部16张独立二读核调值、附标、空白与边界。',layout={str(i):'verified' for i in range(172,176)},corrections=[],specific_issues=[],tone_needs_review=[[173,6,3]])
d['policies']['legacy_glyphs']+='EYωʃ'
def issue(p,r,c,code,msg):d['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=msg))
def corr(p,r,c,new,reason):d['corrections'].append(dict(page=p,row=r,column=c,new=new,reason=reason))
corr(175,21,3,'dω³³','二读确认元音为明显双圆底ω形，初读错录ɑ；忠实候选改暂记ω，精确Unicode待符号册。')
issue(175,21,3,'GLYPH_ENCODING_UNRESOLVED','原图双圆底ω形暂记Greek omega，不能据邻行dɑ同化。')
issue(173,6,3,'SOURCE_UNMARKED_TONE','原图by21 ly tu13中间ly未见独立调值；原样保留，不继承邻格33调。')
issue(172,1,2,'SOURCE_VARIANTS','原图分号两读完整保留在同格。')
for p,r,c,msg in [(172,13,4,'末调34'),(172,17,4,'p后调34而瓜列33'),(172,23,3,'首调34'),(172,23,4,'首及第三调34'),(173,7,3,'末n51'),(173,17,1,'末调34'),(173,23,3,'首及第三调34'),(174,7,2,'两调51'),(174,12,4,'首调34'),(174,20,4,'首调34'),(175,7,1,'末调51'),(175,17,1,'首调34')]:issue(p,r,c,'SOURCE_UNUSUAL_TONE',msg+'原图可辨，照录不据系统修正。')
issue(174,9,4,'SOURCE_THREE_DIGIT_TONE','原图末调213照录。')
for p,r,c,msg in [(173,3,3,'末音节ɕ后Y形元音暂记Y'),(173,28,2,'两E形元音暂记大写E，不替为ε'),(173,28,3,'末E形元音暂记E'),(175,16,2,'第二声母长s形/ʃ形暂记ʃ，符号册未裁定'),(175,17,3,'末u同时可见上波浪与下标，暂记ũ̠；下附标短横或点形仍未定'),(175,22,3,'d及dz系后撇号照录，不因浊音期待删送气')]:issue(p,r,c,'GLYPH_ENCODING_UNRESOLVED',msg+'。')
(R/f'data/ocr/{B}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
