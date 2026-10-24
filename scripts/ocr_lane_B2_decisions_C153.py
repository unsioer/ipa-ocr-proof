# coding: utf-8
import json
from pathlib import Path
ROOT=Path(__file__).absolute().parents[1]
base=json.loads((ROOT/'data/ocr/C141_144_review_decisions.json').read_text(encoding='utf-8'))
base.update(layout={str(p):'verified' for p in range(176,180)},corrections=[],specific_issues=[],tone_needs_review=[])
base['policies']['legacy_glyphs']+='ɦɟɯ'
def issue(p,r,c,code,message):base['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=message))
issue(176,17,4,'SOURCE_TONE_34','首音节原印上标34，已二读核对，保留34不依音系更改。')
issue(177,8,1,'LONG_READING_CHECK','同格五音节长串及重复si音节已对图；均属本格，没有并入邻行。')
issue(177,16,2,'SOURCE_GLYPH_REVIEW','中部呈J/ɟ形辅音暂记ɟ；精确Unicode对应仍待符号册，不能据音系替换。')
issue(178,11,4,'SOURCE_BARRED_U','两音节元音呈贯穿短横的u形，暂记ɯ；其与u/ɯ的精确原书字形对应待符号册裁决。')
issue(178,13,3,'SOURCE_GLYPH_REVIEW','末音节旧式ɒ形基字暂记ɒ；与后部字形连写，Unicode对应仍未审定。')
issue(179,1,2,'LONG_READING_CHECK','两组读音及分号在同一果子格内原貌保留，已核对整格边界与调值。')
(ROOT/'data/ocr/C153_156_review_decisions.json').write_text(json.dumps(base,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
