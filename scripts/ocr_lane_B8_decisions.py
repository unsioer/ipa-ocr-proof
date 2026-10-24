# coding: utf-8
import json,csv,datetime,unicodedata
from pathlib import Path
batch='C325_328'; base=Path('data/ocr'); d=json.loads((base/'C309_312_review_decisions.json').read_text(encoding='utf8'));d.update(reviewer='agent:Codex-B8',review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),corrections=[],specific_issues=[],tone_needs_review=[])
d['policies']['legacy_glyphs']='ᴀɪɒɛεʅɿʑʂɣʉɬɷ'
def issue(p,r,c,code,msg):d['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=msg))
for p,r,c in [(348,9,4),(349,9,3),(350,17,1),(350,17,2),(350,17,3),(350,17,4),(350,19,1),(350,19,2),(350,19,3),(350,19,4),(350,20,1),(350,20,2),(350,20,3),(350,20,4),(351,17,1),(351,17,2),(351,19,1),(351,19,2)]:issue(p,r,c,'SOURCE_NASAL_MARK','可见元音上波/短横，暂记鼻化附标；原字形与Unicode对应待核。')
issue(348,9,1,'SOURCE_NO_TONE','末mær未见调值；原印照录，不补调。');d['tone_needs_review'].append([348,9,1])
issue(349,1,1,'SOURCE_GLYPH_CHECK','末元音开口及下伸笔不清，mɑ暂存候选待核。')
issue(351,1,2,'SOURCE_GLYPH_CHECK','末音节重叠辅音及下附标低清，候选n̠d̠u待核。')
d['corrections']=[dict(page=348,row=1,column=3,new='bɔ̠²¹s̠u²¹；lɣ³³dɣ³³',reason='二读无改动')] if False else [dict(page=348,row=28,column=1,new='mᴇ⁵⁵tu̠⁵⁵',reason='二读确认元音小型大写E字形，初稿ε改为ᴇ并保留字形编码疑点。')]
issue(348,28,1,'LEGACY_E_GLYPH','小型大写E暂记ᴇ，字形编码仍待核。')
(base/f'{batch}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
