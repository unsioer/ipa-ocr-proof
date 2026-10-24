# coding: utf-8
import json,datetime
from pathlib import Path
b='C213_216'
d=json.loads(Path('data/ocr/C205_208_review_decisions.json').read_text(encoding='utf-8'))
d.update(reviewer='agent:Codex-B5-multimodal',review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),layout={str(p):'verified' for p in range(236,240)},corrections=[],specific_issues=[])
def issue(p,r,c,code,msg):d['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=msg))
issue(236,11,3,'SOURCE_FOUR_DIGIT_TONE','原图上标连续2122照录；是否排印连写或分段未定，不按音系改写。')
issue(236,16,4,'SOURCE_TONE_ABSENT','中间t‘ɣ后未见上标调值，保留无调串；是否漏印未定。')
d['tone_needs_review']=['yndy2016-p0236-t01-r11-c03','yndy2016-p0236-t01-r16-c04']
for r in [13,14]:issue(238,r,3,'SOURCE_OVERARC','后部音节上方有弧形连接附标，范围与Unicode未定；另存source_annotations。')
issue(238,1,4,'SMALL_LONG_READING','本格长串字号特别小，读音和分隔保留候选，需人工复核。')
d['corrections']=[dict(page=238,row=1,column=4,new='ʔᴀ²¹mo̠³³tɕ‘ɪ⁵⁵ɕɪ⁵⁵；tɕ‘ɪ⁵⁵ɬʌ³³ɕɪ⁵⁵[?]',reason='二读长串小字，末变体局部字形难以确定，保留整体候选并附局部疑问。')]
Path(f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=Path('scripts/ocr_lane_B5.py');s=p.read_text(encoding='utf-8');s=s.replace("unicodedata.normalize('NFD',value)","unicodedata.normalize('NFD',''.join(ch for ch in value if ch not in 'ç'))")
p.write_text(s,encoding='utf-8')
