# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime,timezone,timedelta
b='D538_541'
d=json.loads(Path('data/ocr/D522_525_review_decisions.json').read_text(encoding='utf8'))
d.update(reviewer='agent:Codex-LB8',review_date=datetime.now(timezone(timedelta(hours=8))).isoformat(),scope='实际查看4原页、4覆盖图、4放大页头和全部16张七行review初读；独立TSV落盘后再次实际查看全部16张review，逐格查边界、调值、附标、空白及多读；非人工审定。',corrections=[],specific_issues=[],tone_needs_review=[])
for p,r,c,new,reason in [(563,26,1,'tʂo̠³³k‘ε³³','二读确认o下可见短横，补初读漏下附标；下横字形编码仍待人工。'),(564,3,4,'nd‘ɣ̄⁵⁵','二读确认末元音上有独立短横，保留上横而不按邻行补调。'),(563,7,3,'ʑə̠³³','二读确认元音下短横，初稿遗漏。')]:d['corrections'].append(dict(page=p,row=r,column=c,new=new,reason=reason))
for p,r,c,msg in [(561,20,2,'原印调值12照录，勿按常见21倒转。'),(563,9,2,'原印三位213照录。'),(564,1,4,'鼻音后圆形尾字母下钩/附标轮廓仍有疑，暂拟ɡ，待符号册。'),(564,3,4,'元音上短横可见，编码暂拟上横，待核其性质。'),(563,22,2,'原印z形下带卷尾，暂拟ʑ，待符号册。'),(562,25,3,'鼻音下短竖与下点对应未定，暂拟成音节附标保留。'),(562,26,3,'鼻音下短竖与下点对应未定，暂拟成音节附标保留。'),(564,24,2,'首辅音横穿竖划字形暂拟ɬ，待符号册。')]:d['specific_issues'].append(dict(page=p,row=r,column=c,code='SOURCE_GLYPH_CHECK',message=msg))
d['tone_needs_review']=[[561,20,2]]
Path(f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
