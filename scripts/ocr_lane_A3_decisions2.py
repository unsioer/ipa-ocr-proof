# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime
x=json.loads(Path('data/ocr/C173_176_review_decisions.json').read_text(encoding='utf-8'))
x.update(review_date=datetime.now().astimezone().isoformat(),layout={str(n):'verified' for n in range(204,208)},corrections=[],specific_issues=[],tone_needs_review=[])
for p,r,c,v,msg in [(204,21,2,'k[?]⁵⁵ kæ⁵³','二读首音节为双环ω形元音，不能径定ɑ，保留k与局部疑问。'),(206,11,1,'lɪ̣²¹ k[?]³³k‘o²¹','二读中元音有横笔，不能径作ɯ，保留可辨部分与调值。'),(207,16,3,'lɪ²¹wɑ²¹v[?]²¹zɑ²¹du̠⁵⁵ŋɯ³³','二读密排中v之后字形仍不清，保留局部[?]而不凭音系补元音。'),(207,23,2,'lo⁵⁵ d[?]³³','二读d后直竖为旧式舌尖元音或l形，不能确定字码。')]:x['corrections'].append(dict(page=p,row=r,column=c,new=v,reason=msg))
for p,r,c,code,msg in [(204,9,4,'SOURCE_THREE_DIGIT_TONE','末调213原印照录。'),(204,20,3,'SOURCE_TONE_NOTE','末调34原印照录，不按常见调改成33。'),(204,21,1,'LONG_READING_CHECK','六音节长串逐节核查，53/33/33/21/33原顺序保留，字符旧式编码待核。'),(205,10,1,'SOURCE_ALTERNATIVE','原印汉字或，保留两读及各调值，不与agent疑问混同。'),(206,9,3,'SOURCE_DETAIL_CHECK','ku后ᴀ上可见波形鼻化，记ᴀ̃候选，精确字形仍需符号册核定。'),(207,4,3,'SOURCE_TONE_NOTE','末调35原印照录。'),(207,16,3,'LONG_READING_CHECK','胳膊为六音节密排候选，完整来源格保留，下附标及中部旧字形待核。'),(204,28,3,'SOURCE_DETAIL_CHECK','首元音为小型大写E形，暂记ᴇ；n下点可见，Unicode对应待核。')]:x['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=msg))
Path('data/ocr/C181_184_review_decisions.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
