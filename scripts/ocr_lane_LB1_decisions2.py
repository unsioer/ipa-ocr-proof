# coding:utf-8
import json,datetime,pathlib
p=pathlib.Path('data/ocr');d=json.loads((p/'D382_385_review_decisions.json').read_text(encoding='utf8'));d.update(review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),corrections=[],specific_issues=[],tone_needs_review=[])
for pg,r,c,new,reason in [(413,28,1,'ɣuɯ⁵⁵','二读末元音为uɯ连写。'),(413,28,2,'ɣuɯ⁵⁵','二读末元音为uɯ连写。'),(416,8,2,'ʐɒ̠²¹','二读声母下部折钩可见，暂以ʐ编码并保留旧字形疑点。'),(416,10,2,'t‘ɯ̠²²','二读元音下短横可见，补下横候选。')]:d['corrections'].append(dict(page=pg,row=r,column=c,new=new,reason=reason))
for pg,r,c,msg in [(413,9,1,'u上弯形可见，初稿ũ候选；确切鼻化/弧形编码待符号册。'),(413,22,1,'n后下置i形暂用nᵢ，准确字形待核。'),(414,17,1,'原印ts送气后到55间未辨明显元音，照录声母和调值，疑原稿漏字。'),(414,22,1,'原印声母后直接55，未强补元音，原稿或编码待核。'),(414,21,1,'ω上帽或上弧可见，帽形编码仅近似候选。'),(414,16,2,'声门音后弯钩元音及下横近似候选，待符号册。'),(415,3,2,'n后小下置字形暂nᵢ，元音旧式形待核。'),(415,28,3,'m下圈可见，暂记0325；不与下横统一。'),(416,8,2,'折钩声母暂以ʐ记，准确旧式Unicode待符号册。'),(416,12,4,'长串旧式ɣ/ɒ与附标逐项保留，精确字形与附着待人工。'),(416,22,4,'末声母后直接21，未见明显元音，照原串保留不补字。')]:d['specific_issues'].append(dict(page=pg,row=r,column=c,code='SOURCE_GLYPH_CHECK',message=msg))
(p/'D390_393_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
