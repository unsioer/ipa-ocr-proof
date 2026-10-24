# coding: utf-8
import json,datetime
from pathlib import Path
d=json.loads(Path('data/ocr/C257_260_review_decisions.json').read_text(encoding='utf-8'))
d['review_date']=datetime.datetime.now().astimezone().isoformat()
d['corrections']=[]
d['specific_issues']=[dict(page=315,row=4,column=3,code='SOURCE_TONE_ABSENT',message='首音节原印未见调值，保留无调串；不得据左列补33，需人工核查。'),dict(page=314,row=6,column=4,code='SOURCE_TONE_34',message='两个34均原印照录，不改为左列13。'),dict(page=315,row=14,column=1,code='SOURCE_TONE_34',message='原印34照录，不按邻点改写。'),dict(page=312,row=28,column=3,code='LEGACY_E_GLYPH',message='原印小型大写E形暂记ɛ，Unicode待符号册裁决。'),dict(page=315,row=21,column=3,code='LEGACY_WEDGE',message='原印楔形元音暂记ʌ，字形及编码待核。')]+[dict(page=p,row=r,column=c,code='LEGACY_OMEGA',message='原印omega样元音暂记ɷ，Unicode需符号册裁决。') for p,r,c in [(312,13,1),(312,21,2)]]
d['tone_needs_review']=['yndy2016-p0315-t01-r04-c03']
Path('data/ocr/C289_292_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
