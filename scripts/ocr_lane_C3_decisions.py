# -*- coding: utf-8 -*-
from pathlib import Path
import json
R=Path(__file__).absolute().parents[1]
d=json.loads((R/'data/ocr/C153_156_review_decisions.json').read_text(encoding='utf-8'))
d.update(reviewer='agent:Codex-C3-multimodal',review_date='2026-10-24',layout={str(p):'verified' for p in range(184,188)},corrections=[],specific_issues=[],tone_needs_review=[])
d['policies']['legacy_glyphs']+='ᴅᴇʏ'
def issue(p,r,c,code,msg):d['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=msg))
def change(p,r,c,new,msg):d['corrections'].append(dict(page=p,row=r,column=c,new=new,reason=msg))
change(184,11,3,'ʂi⁵⁵ mu³³','二读见s下卷曲为声母字形，初读误作i下两点；旧式声母编码仍待核。')
change(184,16,3,'ʂɿ²¹ buɯ²¹','二读末尾为与u连写的u形元音，不是初读误输入的π；双u字形编码待核。')
change(186,1,4,'mu³³：mu³³ lu³³','二读分隔符呈竖排两点，初读分号更正为冒号；保留原书同格两组读音。')
change(187,11,2,'mu³³ lo²² tçuɯ²² ko²² mu³³ lo²² nɪ³³ pᴀ̠³³','二读末部鼻音后的字形更近I，去除初读多加的ʑ；压缩字串仍需人工核。')
for p,r,c,msg in [(184,12,2,'首音节原印34，保留不据音系改值。'),(185,12,1,'首音节原印34。'),(185,23,3,'末调原印34，倒数第二调35，与邻列不同照录。'),(186,9,3,'原书印213三位调值，保留。'),(186,17,3,'首音节原印34。'),(187,8,2,'第二音节原印31，保留。'),(187,9,2,'首音节原印213，末部lm字形仍需核对。')]:issue(p,r,c,'SOURCE_TONE_NOTE',msg)
for p,r,c,msg in [(184,15,3,'bie后至nu之间未见上标；不补调值。'),(187,11,2,'本格八音节压缩长串，逐组调值33/22/22/22/33/22/33/33已二读；中部u形及末部鼻音/I需人工核。'),(187,27,3,'中部辅音组呈tb形，暂记tb，不能据音系换成常见声母。'),(187,9,3,'长串五音节及44/44调已核，不并邻格。'),(184,21,2,'首音节斜z/A形和后音节舌尖元音暂记ʑʌ/tʂ‘ɣ，旧式字形待符号册。')]:issue(p,r,c,'SOURCE_GLYPH_REVIEW',msg)
(R/'data/ocr/C161_164_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
