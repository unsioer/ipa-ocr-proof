# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime,timezone,timedelta
root=Path(__file__).absolute().parents[1]
b='D414_417'
d=json.loads((root/'data/ocr/D402_405_review_decisions.json').read_text(encoding='utf8'))
d['review_date']=datetime.now(timezone(timedelta(hours=8))).isoformat()
d['corrections']=[dict(page=p,row=r,column=c,new=v,reason=m) for p,r,c,v,m in [
 (439,1,1,'fə̠³³','二读schwa下横可见，补初稿漏附标。'),
 (439,1,3,'fə̠³³','二读schwa下横可见，补初稿漏附标。'),
 (438,10,1,'dẓi̠³³','二读元音下横可见，补初稿漏附标。'),
 (438,10,3,'dẓi̠²¹','二读元音下横可见，补初稿漏附标。'),
 (438,16,4,'dẓi̠³³to³³','二读首元音下横可见，补初稿漏附标。'),
 (437,26,2,'dẓi̠²¹','二读元音下短横可见，补初稿漏附标。')]]
d['specific_issues']=[dict(page=p,row=r,column=c,code=code,message=m) for p,r,c,code,m in [
 (438,27,4,'SOURCE_TONE_CHECK','原印调值仅1，未从左格补21；原稿疑漏调值。'),
 (440,19,2,'SOURCE_GLYPH_CHECK','小型大写A上波纹可见，候选ᴀ̃，精确编码待核。'),
 (439,1,2,'SOURCE_GLYPH_CHECK','末元音圆环带下伸形暂q候选，非确定拉丁q，待符号册裁决。'),
 (439,2,2,'SOURCE_GLYPH_CHECK','首音节元音圆环带下伸形暂q候选，非确定拉丁q，待符号册裁决。'),
 (440,1,3,'SOURCE_GLYPH_CHECK','或读末元音圆环下伸形暂q候选，需人工/符号册。'),
 (440,24,2,'SOURCE_GLYPH_CHECK','起首交叉l形暂ɬ编码，精确旧式字形待核。')]]
d['tone_needs_review']=[[438,27,4]]
(root/f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
