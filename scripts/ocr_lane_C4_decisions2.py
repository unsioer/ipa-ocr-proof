# -*- coding: utf-8 -*-
from pathlib import Path
import json
R=Path(__file__).absolute().parents[1]
d=json.loads((R/'data/ocr/C185_188_review_decisions.json').read_text(encoding='utf-8'))
d.update(layout={str(p):'verified' for p in range(212,216)},corrections=[],specific_issues=[],tone_needs_review=[])
def issue(p,r,c,code,msg):d['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=msg))
def change(p,r,c,new,msg):d['corrections'].append(dict(page=p,row=r,column=c,new=new,reason=msg))
change(213,10,2,'tçi²² be̠³³：go̠²¹','二读分隔符为竖排两点，初录分号更正。')
change(213,1,2,'tçe⁵⁵ p‘ᴀ³³：tç‘i³³p‘ᴀ³³','二读同格读音间竖排两点，改为冒号。')
change(214,18,3,'tç‘i³³çi⁵⁵ne̠³³ŋə²¹ku³³','二读末ku并非双u字形，删除初读多加ɯ。')
change(215,8,1,'[?]ᴅ²¹','二读声母为t/侧擦音叠笔旧形，无法据图确定Unicode，保留局部疑问。')
change(215,8,2,'[?]ᴅ²¹ p‘ɪ⁵⁵','二读首声母t/侧擦音叠笔旧形编码不能裁决，不把猜测ɬ当已定。')
change(215,11,2,'[?]o²¹ p‘ɪ²²','二读首辅音有竖笔横穿，非可靠标准ɬ；局部疑问不按音系补。')
for p,r,c,msg in [(213,18,2,'首调原印34，照录。'),(214,9,2,'中音节原印213，保留。'),(214,17,4,'首调原印34。'),(214,21,4,'首tçI后未见上标，不补调。'),(215,9,1,'原印213三位调值照录。'),(215,9,2,'第二音节原印213。'),(215,17,2,'末音节原印34，与邻列13不同，照录。')]:issue(p,r,c,'SOURCE_TONE_NOTE',msg)
for p,r,c,msg in [(212,7,3,'脐带长串五音节；末部tʂD/ʂɿ旧形编码待核，全部上标51/21/21/33/33已核。'),(212,10,3,'原书dm形中段与双u难分，暂存原貌候选dm；长串逐组33/21/55/55/33/33已核，须人工。'),(212,28,3,'长串末tçE³³在格右侧，原图与裁片可见，review拼接宽度边缘有邻格侵入，来源bbox保留。'),(214,20,3,'原印hua³³ mia³³ tsI²¹逐字保留，不因疑似借词改写。'),(214,11,1,'末元音横穿形暂记ɯ̟，原书字母与附标区分未定。'),(215,4,1,'首声母t及侧擦形连字暂记tɬ，不认定Unicode已审定。'),(215,4,2,'首声母同上一列旧式连字tɬ，待符号册。'),(215,4,3,'首声母同上一列旧式连字tɬ，待符号册。'),(215,16,3,'独立I形下有点，暂记ɪ̣；附着和编码需人工。')]:issue(p,r,c,'SOURCE_GLYPH_REVIEW',msg)
(R/'data/ocr/C189_192_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
