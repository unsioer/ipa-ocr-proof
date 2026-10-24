# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime
x=json.loads(Path('data/ocr/C165_168_review_decisions.json').read_text(encoding='utf-8'))
x.update(reviewer='agent:Codex-A3-multimodal',review_date=datetime.now().astimezone().isoformat(),layout={str(n):'verified' for n in range(196,200)},corrections=[],specific_issues=[],tone_needs_review=[])
x['scope']='Actually viewed all four source pages, overlays and sixteen seven-row sheets for first reading; saved primary TSV before independently re-viewing all sixteen sheets to inspect every tone, diacritic, blank and boundary. Human approval zero.'
x['policies']['legacy_glyphs']+='ǫӕæ'
for p,r,c,v,msg in [(196,9,1,'nᴀ³³ mær³³','二读将误输入的西里尔ӕ改为拉丁æ，保留旧式元音编码待核。'),(196,9,2,'nᴀ³³ sær³³','二读将误输入的西里尔ӕ改为拉丁æ，保留旧式元音编码待核。'),(196,21,1,'kɔ̠³³ ʂæ³³','二读将误输入的西里尔ӕ改为拉丁æ，保留旧式元音编码待核。'),(198,9,2,'nu⁴⁴ sær⁴⁴','二读将误输入的西里尔ӕ改为拉丁æ，保留旧式元音编码待核。'),(199,21,2,'mv̩⁵³ næ³³','二读将误输入的西里尔ӕ改为拉丁æ，保留旧式元音编码待核。'),(199,21,3,'mv̩⁵³ næ³³ be³³','二读将误输入的西里尔ӕ改为拉丁æ，保留旧式元音编码待核。'),(197,3,1,'nᴀ²¹tɕ[?]⁵⁵','二读末元音呈Y形，无法确定旧式字形Unicode，不径定ɣ。'),(198,11,1,'nu̠³³ q[?]²¹ tʂo²²','二读中部元音有横笔，不能确定为普通ɯ，保留q及局部疑问。')]:x['corrections'].append(dict(page=p,row=r,column=c,new=v,reason=msg))
for p,r,c,code,msg in [(197,9,3,'SOURCE_THREE_DIGIT_TONE','末音节原印213，逐节对图保留。'),(198,9,4,'SOURCE_THREE_DIGIT_TONE','末音节原印213，逐节对图保留。'),(196,11,2,'LONG_READING_CHECK','五音节紧排，逐节复查并保留原顺序，未裁掉末调33。'),(196,11,3,'LONG_READING_CHECK','六音节紧排，mo22后ɬo22buɯ21保留；旧字形编码另待核。'),(198,16,1,'LONG_READING_CHECK','四音节密排，原格末调21均在裁片内；附标精确编码待核。'),(198,16,2,'SOURCE_DETAIL_CHECK','成音节m下有短横/点形，暂记m̠但编码未定，不据音系改成m̩。'),(199,25,3,'SOURCE_DETAIL_CHECK','末元音下部弯钩/短横可见，暂记ɤ̠，确切Unicode待符号册。')]:x['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=msg))
Path('data/ocr/C173_176_review_decisions.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
