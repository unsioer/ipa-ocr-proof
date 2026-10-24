# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime
x=json.loads(Path('data/ocr/C197_200_review_decisions.json').read_text(encoding='utf-8'))
x.update(reviewer='agent:Codex-A4-multimodal',review_date=datetime.now().astimezone().isoformat(),layout={str(n):'verified' for n in range(228,232)},corrections=[],specific_issues=[],tone_needs_review=[])
for p,r,c,v,msg in [(228,28,2,'z̠ᴇ²¹','二读末元音为E形旧字非普通ɛ，保留旧字形待符号册。'),(229,8,2,'tɬɛ̠[?]²¹','二读声母中部竖笔有疑，保留局部疑问而不强定tɬ。'),(230,15,1,'mi⁵⁵ xiɛ̃[?]²¹','二读末元音上方附标可见，基字及鼻化附着需符号册裁定。'),(230,15,3,'xiɛ̃[?]²¹ no²¹','二读首元音上方附标可见，基字及鼻化附着需符号册裁定。'),(231,13,2,'ʔᴅ³³tɯ[?]³³tɯ[?]³³','二读两元音横笔连接旧式u形，暂记ɯ并保留疑问。')]:x['corrections'].append(dict(page=p,row=r,column=c,new=v,reason=msg))
for p,r,c,code,msg in [(228,9,3,'SOURCE_THREE_DIGIT_TONE','中音节原印213保留。'),(228,17,2,'SOURCE_NONSTANDARD_TONE','中调34按原印保存，不按常见调值替换。'),(230,9,3,'SOURCE_THREE_DIGIT_TONE','两个音节均为213，分别对图保存。'),(230,9,4,'SOURCE_THREE_DIGIT_TONE','末音节213照录。'),(230,22,3,'SOURCE_NONSTANDARD_TONE','末调31按原印保存。'),(231,8,2,'LONG_READING_CHECK','五音节密排串按原顺序保留，末调33未裁掉。'),(231,21,2,'SOURCE_DETAIL_CHECK','末元音ω形旧字保持编码待核，不按邻点补写。'),(228,21,2,'SOURCE_DETAIL_CHECK','首音节元音ω形，暂记ω且待符号册。')]:x['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=msg))
Path('data/ocr/C205_208_review_decisions.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
