# coding: utf-8
import json,datetime
from pathlib import Path
b='C249_252';d=json.loads(Path('data/ocr/C237_240_review_decisions.json').read_text(encoding='utf-8'))
d.update(review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),layout={str(p):'verified' for p in range(272,276)},corrections=[],specific_issues=[],tone_needs_review=[])
def fix(p,r,c,new,msg):d['corrections'].append(dict(page=p,row=r,column=c,new=new,reason=msg))
def issue(p,r,c,code,msg):d['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=msg))
fix(273,23,1,'mḁ²¹tsɪ⁵⁵','二读m下为空心圈而非实点，改为下圈候选，精确编码待核。')
fix(273,23,2,'mḁ²¹tsɪ⁵⁵ni̥²¹mo²¹','二读m、n下均为空心圈而非实点，保留音节和调值。')
fix(273,23,3,'ni̥²¹mo²¹','二读n下为空心圈而非实点，编码待核。')
fix(274,7,2,'ʂa⁵⁵vṳ[?]⁵⁵','二读u下有双点样附标，存在可见，Unicode未定。')
fix(274,16,2,'ʔvṳ[?]²¹dʑɑ⁵⁵','二读u下双点样附标保留并标记编码疑问。')
issue(275,13,2,'SOURCE_OVERARC','末两音节上方弧形附标清晰，范围/功能/Unicode未定，另存source_annotations。')
issue(272,21,1,'OLD_OMEGA_GLYPH','末元音近omega形，暂记ω；与其他元音编码对应未裁决。')
for p,r,c in [(272,17,4),(273,6,1),(274,5,3),(274,6,1)]:issue(p,r,c,'SOURCE_UNUSUAL_TONE','原印34保留，不按参考调类改写。')
Path(f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
