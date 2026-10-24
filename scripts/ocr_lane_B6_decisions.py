# coding: utf-8
import json,datetime
from pathlib import Path
b='C237_240';d=json.loads(Path('data/ocr/C225_228_review_decisions.json').read_text(encoding='utf-8'))
d.update(reviewer='agent:Codex-B6-multimodal',review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),layout={str(p):'verified' for p in range(260,264)},corrections=[],specific_issues=[],tone_needs_review=[])
def fix(p,r,c,new,msg):d['corrections'].append(dict(page=p,row=r,column=c,new=new,reason=msg))
def issue(p,r,c,code,msg):d['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=msg))
fix(260,20,1,'a³³vṳ[?]⁵⁵a³³ma³³','二读u下双点样附标清晰存在，具体编码未定，保留候选加疑问。')
fix(261,4,3,'ṃ⁵⁵ṃ²¹','二读两鼻音下为点形附标；初读下横线改下点候选，编码仍待核。')
issue(263,27,3,'SOURCE_SINGLE_DIGIT_TONE','末调原图仅见单个上标3，照录不补33。');d['tone_needs_review'].append('yndy2016-p0263-t01-r27-c03')
issue(262,12,1,'SOURCE_UNUSUAL_TONE','首音节原印34，照录不按参考调类改写。')
Path(f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
