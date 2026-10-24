# coding: utf-8
import json,datetime
from pathlib import Path
d=json.loads(Path('data/ocr/C257_260_review_decisions.json').read_text(encoding='utf-8'))
d['review_date']=datetime.datetime.now().astimezone().isoformat()
d['corrections']=[dict(page=304,row=11,column=2,new='çɪ̱⁵⁵ k‘ᴀ̱⁵⁵',reason='二读见第一音节衬线元音下短横，初读漏录；编码待核。')]
d['specific_issues']=[dict(page=305,row=12,column=2,code='SOURCE_TONE_34',message='原印34照录，不凭常见调值改写。'),dict(page=306,row=20,column=2,code='SOURCE_TONE_34',message='原印34照录。'),dict(page=304,row=28,column=1,code='LEGACY_E_GLYPH',message='前两音节原印小型大写E形暂记ɛ，Unicode需符号册核定。')]+[dict(page=305,row=r,column=c,code='LEGACY_OMEGA',message='原印omega样元音暂记ɷ，Unicode需符号册核定。') for r,c in [(13,1),(13,3)]]
d['tone_needs_review']=[]
Path('data/ocr/C281_284_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
