# -*- coding: utf-8 -*-
from pathlib import Path
import json
R=Path(__file__).absolute().parents[1]
d=json.loads((R/'data/ocr/C161_164_review_decisions.json').read_text(encoding='utf-8'))
d.update(reviewer='agent:Codex-C4-multimodal',review_date='2026-10-24',layout={str(p):'verified' for p in range(208,212)},corrections=[],specific_issues=[],tone_needs_review=[])
def issue(p,r,c,code,msg):d['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=msg))
def change(p,r,c,new,msg):d['corrections'].append(dict(page=p,row=r,column=c,new=new,reason=msg))
change(208,28,2,'li̠²¹ṇ⁵⁵ma³¹ko³³','二读ma上标为31，初读误输入33。')
change(209,1,1,'lᴀ̠⁵⁵tʂɿ³³zo³³：lᴀ̠⁵⁵di²¹zo³³','二读分隔符是竖排两点，保留同格两读。')
change(210,11,4,'nᴀ⁵⁵ko²²p‘ε³¹lɪ̠²¹','二读pε后的调值为31，初读误录33。')
change(210,12,2,'pĩ³³ ndɣ̠²¹','二读pi上方为短弯鼻化形，非平直长音号；鼻化编码仍待符号册核。')
change(208,10,3,'le̠²¹tʂi³³mo³³ni²¹lu⁵⁵ t‘ɯ⁵⁵','二读lu后没有额外u形基字，初读误连写为luɯ。')
for p,r,c,msg in [(209,4,3,'原印34照录。'),(209,15,3,'lie后原图未见独立调值，不补。'),(210,9,2,'两音节均原印213，保留三位调值。'),(210,18,2,'首调原印34。'),(211,4,2,'末nI原图未见上标，不补调值。')]:issue(p,r,c,'SOURCE_TONE_NOTE',msg)
for p,r,c,msg in [(208,10,4,'中部z形字母及33上标压缩并排，保留z³³并交人工核。'),(208,11,3,'五音节长串逐组21/33/21/55/22；双u形编码待核。'),(210,27,3,'末ɣɣ呈两个Y形旧元音，保留双字符暂记，精确编码待符号册。'),(211,11,1,'末元音有横穿形，暂记nɯ̟，不据音系改写。'),(211,11,2,'末部同一横穿元音字形暂记ɯ̟，附标与旧式字母区别待核。')]:issue(p,r,c,'SOURCE_GLYPH_REVIEW',msg)
(R/'data/ocr/C185_188_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
