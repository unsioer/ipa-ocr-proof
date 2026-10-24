# coding: utf-8
import json,datetime
from pathlib import Path
d=json.loads(Path('data/ocr/C257_260_review_decisions.json').read_text(encoding='utf-8'))
d['review_date']=datetime.datetime.now().astimezone().isoformat()
d['corrections']=[dict(page=292,row=24,column=4,new='dzɪ̱³³n̥ᴀ̱²¹',reason='二读见末元音下有短横，初读漏录；附标编码待核。')]
d['specific_issues']=[dict(page=p,row=r,column=c,code='LEGACY_OMEGA',message='原印omega样元音暂记ɷ，Unicode需符号册与人工核定。') for p,r,c in [(292,13,1),(292,13,4),(292,21,1),(292,21,3),(292,21,4),(293,13,1),(293,21,2),(295,13,2)]]
d['specific_issues'] += [dict(page=294,row=14,column=2,code='SOURCE_TONE_34',message='原印首调34照录，未按常见调值改写。'),dict(page=294,row=23,column=1,code='SOURCE_TONE_34',message='原印34照录，邻列55不作为更正依据。'),dict(page=294,row=26,column=4,code='CONSONANT_GLYPH',message='原印辅音z样卷曲字形暂记ʑ，与左列ɕ不同，Unicode待核。'),dict(page=295,row=28,column=3,code='VOWEL_GLYPH',message='末音节原印小型大写E样元音暂记ɛ，Unicode需符号册裁决。')]
d['tone_needs_review']=[]
Path('data/ocr/C269_272_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
