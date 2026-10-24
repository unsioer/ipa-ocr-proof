# coding:utf-8
import json,datetime,pathlib
p=pathlib.Path('data/ocr'); batch='D382_385'
d=json.loads((p/'C373_376_review_decisions.json').read_text(encoding='utf8'));d.update(reviewer='agent:Codex-LB1',review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),scope='Actual four source images, four overlays and all 16 seven-row review sheets first read; initial TSV saved then all 16 review sheets actually viewed again, checking every cell tones, marks and blanks.',corrections=[],specific_issues=[],tone_needs_review=[])
for pg,r,c,new,reason in [(405,16,1,'ba²¹ 或 ɣuɯ³³','二读末元音为u与ɯ连写，保留原印多读。'),(406,9,3,'tɕ‘iᴀ̃²¹³','二读上鼻化符号可见，保留候选鼻化。'),(408,24,2,'tɕᴀ²¹ti³³','二读首声母有附加卷曲，暂记tɕ，精确旧字形仍待符号册。')]:
 if (pg,r,c)==(406,9,3):continue
 d['corrections'].append(dict(page=pg,row=r,column=c,new=new,reason=reason))
for pg,r,c,msg in [(405,11,1,'原印形似xtt，上下文仍不能确定元音具体字形，忠实候选不按音系改。'),(405,15,3,'鼻音后小型下置i形，nᵢi仅近似编码，待符号册。'),(405,23,2,'n下小圈可见，暂记0325；确切附着待人工。'),(406,9,3,'元音上鼻化与旧式ᴀ并存，编码待核。'),(406,11,3,'元音上鼻化附标，旧式字形精确编码待核。'),(406,26,3,'上鼻化附标及旧式ᴀ编码待核。'),(407,24,1,'末调32照原印保留，不能按语言点常调改。'),(408,21,1,'末元音为双弯ω形，暂用希腊ω候选，符号册待裁决。'),(408,24,2,'首声母细折钩字形暂记tɕ，仍待编码裁决。')]:d['specific_issues'].append(dict(page=pg,row=r,column=c,code='SOURCE_GLYPH_CHECK',message=msg))
(p/f'{batch}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
