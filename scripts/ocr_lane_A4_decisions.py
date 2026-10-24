# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime
x=json.loads(Path('data/ocr/C173_176_review_decisions.json').read_text(encoding='utf-8'))
x.update(reviewer='agent:Codex-A4-multimodal',review_date=datetime.now().astimezone().isoformat(),layout={str(n):'verified' for n in range(220,224)},corrections=[],specific_issues=[],tone_needs_review=[])
x['policies']['legacy_glyphs']+='ωǫœø'
for p,r,c,v,msg in [(220,10,2,'ɣᴅ²² mᴀ³³','二读确认首音节元音为D形旧字，原初读已用ᴅ，此处不改'),(222,11,4,'zo²¹nuɯ³³tɕ‘u[?]²¹','二读末元音有横笔，不能径认普通u，保留局部疑问。'),(223,2,3,'no³³ nɣ⁵⁵','二读末元音为Y形旧字，修正初录v并保留旧字形编码疑点。'),(220,14,4,'se⁵³ia⁴⁴','二读核实调值53与44，原初读已相同')]:
 if msg.endswith('相同') or '不改' in msg:continue
 x['corrections'].append(dict(page=p,row=r,column=c,new=v,reason=msg))
for p,r,c,code,msg in [(220,9,2,'SOURCE_THREE_DIGIT_TONE','原印213照录，未改成常见双数字。'),(220,9,3,'SOURCE_THREE_DIGIT_TONE','首音节原印213照录。'),(220,9,4,'SOURCE_THREE_DIGIT_TONE','首音节原印213照录。'),(221,9,3,'SOURCE_THREE_DIGIT_TONE','末调213按原图照录。'),(221,12,1,'SOURCE_NONSTANDARD_TONE','首调34按原图照录。'),(221,10,1,'SOURCE_NONSTANDARD_TONE','首调31按原图照录。'),(223,23,3,'SOURCE_DETAIL_CHECK','首音节n下圈可见，暂用n̥，确切Unicode和附着对象待符号册。'),(222,13,3,'SOURCE_DETAIL_CHECK','中间元音为ω状旧字，暂录ω且保留编码待核。'),(220,10,3,'LONG_READING_CHECK','5音节连续串逐节核调，末mo33在裁片边界内。')]:x['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=msg))
Path('data/ocr/C197_200_review_decisions.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
