# coding:utf-8
from pathlib import Path
import json
R=Path(__file__).absolute().parents[1]
p=R/'scripts/ocr_lane_C5_readings.py';p.write_text(p.read_text(encoding='utf-8').split("if __name__")[0],encoding='utf-8')
p=R/'scripts/ocr_lane_C5_finalize.py';s=p.read_text(encoding='utf-8').replace("normalize('NFD',value)","normalize('NFD',value.replace('ç',''))")
s=s.replace("            reviews.append({k:","            r['source_annotations'] = decisions.get('source_annotations',{}).get(r['record_id'],[])\n            reviews.append({k:")
p.write_text(s,encoding='utf-8')
d=json.loads((R/'data/ocr/C189_192_review_decisions.json').read_text(encoding='utf-8'))
d.update(reviewer='agent:Codex-C5-multimodal',layout={str(p):'verified' for p in range(232,236)},corrections=[],specific_issues=[],tone_needs_review=[],source_annotations={})
d['policies']['legacy_glyphs']=d['policies']['legacy_glyphs'].replace('ç','')
def ch(p,r,c,new,reason):d['corrections'].append(dict(page=p,row=r,column=c,new=new,reason=reason))
def issue(p,r,c,msg):d['specific_issues'].append(dict(page=p,row=r,column=c,code='SOURCE_GLYPH_REVIEW',message=msg))
ch(232,1,1,'no²¹ ts‘o³³：no²¹be³³','二读分隔为竖两点，改冒号。')
ch(232,1,2,'tsɯ⁵⁵ be³³：tsɯ⁵⁵be³³çe²¹','二读分隔为竖两点，改冒号。')
ch(234,1,1,'s̠ɭ⁵⁵ no²¹：ɬi̠⁵⁵zᴅ²¹','二读分隔为竖两点，改冒号；侧擦字形仍待核。')
ch(235,1,3,'mo²¹ ne³³：ne³³','二读两读之间为竖两点。')
ch(235,28,2,'zụ³³pa²¹','二读u下附标，不是初读圆唇滑音ɥ。')
issue(235,16,2,'原书pa³³上方有独立上弧，未以猜测Unicode混入原串，见source_annotations。')
d['source_annotations']['yndy2016-p0235-t01-r16-c02']=[dict(kind='unencoded_upper_arc',target='pa³³',description='原书pa³³上方弧形记号，语义及编码未定')]
for p,r,c,msg in [(232,9,3,'末调原印213。'),(232,12,2,'首调原印34。'),(233,4,2,'原印35。'),(233,5,3,'原印34。'),(233,9,2,'首调原印213。'),(233,9,3,'首调原印213。'),(234,6,2,'末调原印34。'),(234,9,2,'两音节原印213/213。'),(235,9,1,'原印213。'),(235,17,1,'原印34。')]:issue(p,r,c,msg)
issue(233,1,3,'首辅音n带下小圈及dz旧式带折形、后ɬ字形编码待符号册；按可见候选保留。')
issue(233,13,2,'du后旧式I样字形，与第三列du不完全同形，暂录duɪ，需人工。')
(R/'data/ocr/C209_212_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
