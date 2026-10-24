# coding: utf-8
import json
from pathlib import Path
ROOT=Path(__file__).absolute().parents[1]
base=json.loads((ROOT/'data/ocr/C133_136_review_decisions.json').read_text(encoding='utf-8'))
base.update(layout={str(p):'verified' for p in range(164,168)},corrections=[],specific_issues=[],tone_needs_review=['yndy2016-p0164-t01-r03-c04','yndy2016-p0165-t01-r04-c01'])
base['policies']['legacy_glyphs']+='ɚʅ'
def issue(p,r,c,code,message):base['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=message))
for p,r,c in [(165,13,1),(165,13,2),(166,13,1)]:issue(p,r,c,'SOURCE_OVERARC','末部两个音节上方可见弧线；范围/作用及Unicode未定，另外保存source_annotations。')
issue(164,3,4,'SOURCE_FLOATING_TONE','do²¹之后另见游离上标33；保留原印，归属及原书排印疑点待人工裁决。')
issue(165,4,1,'SOURCE_MISSING_TONE','首音节ŋε旁未见上标调值，不根据其他行补调；调值状态needs_review。')
issue(167,6,1,'SOURCE_TONE_34','末音节可见上标34，按原印保存，不改成33。')
issue(166,4,1,'SOURCE_GLYPH_REVIEW','第二音节单独旧式ʅ/弯钩字形对应未定，暂记ʅ，不凭音系补字。')
issue(164,4,4,'SOURCE_GLYPH_REVIEW','首声母呈ɦ/h形连笔，暂记ɦ‘，精确基字与送气标记待人工。')
base['corrections']=[dict(page=165,row=9,column=3,new='mo̠²¹ ʑɪ̠²¹³',reason='二读末音节小型大写I形下可见短下横，初读漏记下横；精确编码待符号册。')]
(ROOT/'data/ocr/C141_144_review_decisions.json').write_text(json.dumps(base,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
