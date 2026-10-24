# coding:utf-8
from pathlib import Path
import json
R=Path(__file__).absolute().parents[1]
d=json.loads((R/'data/ocr/C209_212_review_decisions.json').read_text(encoding='utf-8'))
d.update(layout={str(p):'verified' for p in range(244,248)},corrections=[],specific_issues=[],tone_needs_review=[],source_annotations={})
def ch(p,r,c,new,msg):d['corrections'].append(dict(page=p,row=r,column=c,new=new,reason=msg))
def issue(p,r,c,msg):d['specific_issues'].append(dict(page=p,row=r,column=c,code='SOURCE_GLYPH_REVIEW',message=msg))
ch(246,6,4,'ko²¹to²¹ku¹³ 或 dze̠²¹gu³¹ku¹³','二读gu后原印31，初读33更正，非典型值照录。')
ch(247,24,1,'[?]ᴀ²¹dze²¹','二读首辅音有侧向横穿笔画，不能把猜测ɬ当确定字形，局部保留疑问。')
ch(245,27,2,'ɣᴅ²¹mu²¹tçe²¹vi³³','二读首元音为D形，不是初录普通o；旧式编码待核。') if False else None
for p,r,c,target,kind,msg in [(244,13,3,'tɯ³³','unencoded_upper_arc','tɯ³³上方独立弧形，未定编码。'),(246,15,1,'go²¹','unencoded_lower_arc','末go下方有弧形线，字母与附标关系未定。')]:
 issue(p,r,c,msg);d['source_annotations'][f'yndy2016-p{p:04}-t01-r{r:02}-c{c:02}']=[dict(kind=kind,target=target,description=msg)]
for p,r,c,msg in [(244,9,1,'首调213。'),(244,9,2,'首调213。'),(244,12,2,'末调34。'),(244,14,3,'首调34。'),(244,23,1,'首调35。'),(246,5,3,'原印34。'),(246,6,1,'原印34。'),(246,6,3,'首调34。'),(246,9,2,'首调213。'),(246,20,4,'首调34。'),(246,21,4,'首调31。'),(247,9,3,'中间dæ原印213。')]:issue(p,r,c,msg)
for p,r,c,msg in [(246,6,4,'原书两种读法间汉字或照录，长串保留；末段gu调值31照原印。'),(246,16,4,'两读间原书或保留，不拆去多读证据。'),(247,14,1,'首旧式元音ɔ与邻行不同，按原图保留，不据邻行统一。'),(244,8,4,'长串中t及侧擦连字暂录tɬ，字形编码仍待符号册。'),(247,1,3,'右边缘有纸张弯曲但完整长串与调值可见，附标仍待编码核定。')]:issue(p,r,c,msg)
(R/'data/ocr/C221_224_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=R/'scripts/ocr_lane_C5_finalize.py';s=p.read_text(encoding='utf-8').replace("if marks or '[?]' in value else", "if marks or '[?]' in value or decisions.get('source_annotations',{}).get(r['record_id']) else")
# Explicitly account for source annotations even when they are outside the candidate string.
s=s.replace("            r['source_annotations'] = decisions.get('source_annotations',{}).get(r['record_id'],[])","            r['source_annotations'] = decisions.get('source_annotations',{}).get(r['record_id'],[])\n            if r['source_annotations']: r['diacritic_status']='needs_review'")
p.write_text(s,encoding='utf-8')
