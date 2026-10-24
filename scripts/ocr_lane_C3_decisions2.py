# -*- coding: utf-8 -*-
from pathlib import Path
import json
R=Path(__file__).absolute().parents[1]
d=json.loads((R/'data/ocr/C161_164_review_decisions.json').read_text(encoding='utf-8'))
d.update(layout={str(p):'verified' for p in range(188,192)},corrections=[],specific_issues=[],tone_needs_review=[])
def issue(p,r,c,code,msg):d['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=msg))
def change(p,r,c,new,msg):d['corrections'].append(dict(page=p,row=r,column=c,new=new,reason=msg))
for p,r,c,msg in [(189,9,3,'末音节原印213，保留三位调值。'),(190,5,2,'首音节原印34。'),(191,6,2,'原印34，不照邻行更换。'),(191,16,1,'末音节原印31，保留。')]:issue(p,r,c,'SOURCE_TONE_NOTE',msg)
for p,r,c,msg in [(188,11,2,'第三音节u形带横笔，暂记ɯ，精确Unicode仍需符号册。'),(188,23,2,'首部m下空心圈与后I形均需符号册，暂记m̥ɪ，不当普通m。'),(188,23,3,'第三音节na下空心圈暂用下圈，附着范围仍需人工核。'),(189,12,3,'原书两个γ形字形暂记ɣɣ，不按音系改为常见元音。'),(190,8,1,'左部带横竖笔形暂记ɬ，右部D形暂记ᴅ；精确编码待核。'),(191,12,2,'原书括号内呈cts簇及33；括号保留，不作为agent疑问。'),(191,14,3,'两端ŋ形与中部ɑ形暂记ŋɑŋ，需符号册核对。')]:issue(p,r,c,'SOURCE_GLYPH_REVIEW',msg)
for p,r,c,msg in [(188,10,1,'青头菌五音节长串33/22/33/55/21已核，未并入邻列。'),(189,7,2,'根须四音节及末两组51/51已核。'),(189,16,1,'根四音节完整保留，与根须后半不同照录。'),(190,1,1,'原书分号两组叶子读音保留。'),(190,1,2,'原书树枝两组读音及分号保留。'),(190,1,3,'原书芽两组读音及分号保留。'),(190,25,3,'原书汉字或连接两读，保留。'),(191,1,1,'原书分号连接花两组读音保留。'),(191,27,2,'原书或连接两读及后鼻音附标保留。')]:issue(p,r,c,'LONG_READING_CHECK',msg)
(R/'data/ocr/C165_168_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
