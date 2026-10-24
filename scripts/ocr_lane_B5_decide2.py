# coding: utf-8
import json,datetime
from pathlib import Path
b='C225_228'
d=json.loads(Path('data/ocr/C213_216_review_decisions.json').read_text(encoding='utf-8'))
d.update(review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),layout={str(p):'verified' for p in range(248,252)},corrections=[],specific_issues=[],tone_needs_review=[])
for c in [1,2,3]:d['specific_issues'].append(dict(page=249,row=13,column=c,code='SOURCE_OVERARC',message='后部音节上方弧形连接附标，范围与Unicode未定；另存source_annotations。'))
d['specific_issues'].append(dict(page=248,row=4,column=2,code='SOURCE_TONE_ABSENT',message='t‘udε³³zu³³首段未见独立调值，原貌连写，不补调。'))
d['tone_needs_review']=['yndy2016-p0248-t01-r04-c02']
d['corrections']=[dict(page=250,row=11,column=2,new='vʉ[?]⁵⁵bu̠²¹',reason='二读首音节元音中横穿过竖笔，初读vu̠不足表达字形，暂记ʉ并保留疑问。'),dict(page=251,row=11,column=1,new='nʉ[?]²¹mo²²lᴀ̠²¹p‘o²¹',reason='二读首音节元音有横穿笔，暂记ʉ并保留编码疑问；不以本点音系裁决。')]
Path(f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
