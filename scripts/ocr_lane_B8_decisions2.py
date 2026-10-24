# coding: utf-8
import json,datetime
from pathlib import Path
base=Path('data/ocr'); d=json.loads((base/'C325_328_review_decisions.json').read_text(encoding='utf8'));d.update(review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),corrections=[],specific_issues=[],tone_needs_review=[]);d['policies']['legacy_glyphs']+='ʐɭᴇ'
def issue(p,r,c,code,msg):d['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=msg))
issue(356,9,4,'SOURCE_THREE_DIGIT_TONE','末上标原印213，按可见三位调保存，不改成两位。')
issue(356,11,2,'SOURCE_NASAL_MARK','ᴀ上波形暂记鼻化，编码与附着待核。')
issue(356,19,4,'SOURCE_GLYPH_CHECK','p‘后鼻音状字形低清，ŋ仅为候选，不能当作已审定。')
issue(356,21,4,'SOURCE_GLYPH_CHECK','首音节后长下伸形暂记ʐɭ，字形组合需符号册裁决。')
issue(358,15,3,'SOURCE_NASAL_MARK','u上短横/波形可见，暂记鼻化附标，附着范围待核。')
issue(359,23,1,'SOURCE_DIACRITIC_CHECK','n下小圈与印点形需核；暂记U+0325，不能视为最终编码。')
d['corrections']=[dict(page=356,row=19,column=4,new='p‘[?]⁵⁵du̠⁵⁵',reason='二读鼻音状基字仍不能确定；撤回初稿ŋ的确定编码，保留局部问号。')]
(base/'C333_336_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
