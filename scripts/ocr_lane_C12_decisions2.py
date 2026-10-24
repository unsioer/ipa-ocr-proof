# coding: utf-8
import json,datetime
from pathlib import Path
d=json.loads(Path('data/ocr/C365_368_review_decisions.json').read_text(encoding='utf-8'))
d.update(review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),corrections=[dict(page=398,row=27,column=2,new='tɕe³³n̩i³³',reason='二读确认声母为tɕ，初读tc/ç字形键入误差。'),dict(page=399,row=1,column=3,new='lɔ²¹xɔ²¹tʂɭ³³ 禄劝县',reason='二读确认来源汉字为禄劝县及前串，原貌保留。')],specific_issues=[dict(page=396,row=18,column=2,code='SOURCE_OVERARC',message='p后i上弧形附标可见，初读暂以帽形编码；弧/帽确切形及Unicode待核。'),dict(page=396,row=20,column=2,code='SOURCE_OVERARC',message='末元音上有弧形，初读帽形仅候选，精确Unicode待核。'),dict(page=396,row=20,column=4,code='SOURCE_OVERARC',message='首元音上弧形暂以帽形候选保存，待符号册裁决。'),dict(page=396,row=9,column=1,code='SOURCE_NASAL_MARK',message='h后旧式元音顶有波浪附标，暂转ʉ̃，需符号册核编码。'),dict(page=397,row=2,column=1,code='SOURCE_NASAL_MARK',message='旧式ᴀ顶波浪鼻化可见，保原貌候选。'),dict(page=398,row=16,column=3,code='LONG_READING_CHECK',message='五音节长串已逐节二读，保留字形和调值。')],tone_needs_review=[])
d['corrections']=d['corrections'][:1]
Path('data/ocr/C373_376_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
