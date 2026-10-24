# coding: utf-8
"""Persist lane B2's actual second visual inspection decisions."""
import json
from pathlib import Path
ROOT=Path(__file__).absolute().parents[1]
batch='C133_136'
base=json.loads((ROOT/'data/ocr/C121_124_review_decisions.json').read_text(encoding='utf-8'))
base.update(reviewer='agent:Codex-B2-multimodal',review_date='2026-10-24',scope='Actually viewed four source pages, four overlays and all sixteen seven-row sheets. Initial 392 cell readings saved before independently re-viewing all sixteen sheets for tones, diacritics, blanks and boundaries; human approval zero.',layout={str(p):'verified' for p in range(156,160)},corrections=[],specific_issues=[])
base['policies']['legacy_glyphs']+='ɯɪæʑ'
def correction(p,r,c,new,reason):base['corrections'].append(dict(page=p,row=r,column=c,new=new,reason=reason))
def issue(p,r,c,code,message):base['specific_issues'].append(dict(page=p,row=r,column=c,code=code,message=message))
correction(156,3,3,'dzo²¹ dzɪ²¹','二读放大图：末元音可见衬线小型大写I形，与初读舌尖ɿ候选分开记录；精确字形仍待符号册。')
correction(156,11,1,'dzo²²tɕɪ⁵⁵vu²²ŋɯ²¹','二读末元音可见ɯ形，保留旧u候选于初读。')
correction(157,9,1,'tɕ‘æ̠r²¹³ puɯ³³','二读双连u形按uɯ候选分开记录，保留旧puɯ以外的初读串不变。') if False else None
issue(157,28,2,'SOURCE_SINGLE_DIGIT_TONE','末音节仅见单个上标5，按可见原印保存，不补成55。')
issue(158,15,3,'SOURCE_UNDERARC','末音节下方可见弧线；范围、作用及Unicode未定，单独保存source_annotations。')
issue(156,6,2,'SOURCE_TONE_34','首音节可见上标34，按原印保存，不依音系改为33。')
issue(158,14,2,'SOURCE_TONE_34','首音节可见上标34，按原印保存。')
issue(158,18,3,'SOURCE_RETROFLEX_GLYPH','首声母呈z下卷/逗点形，暂记ʑ；与其他lane的ʐ折叠对应待符号册裁决。')
issue(158,19,3,'SOURCE_RETROFLEX_GLYPH','声母呈z下卷/逗点形，暂记ʑ；字形编码未定。')
issue(159,19,2,'SOURCE_RETROFLEX_GLYPH','声母呈z下卷/逗点形，暂记ʑ；字形编码未定。')
(ROOT/f'data/ocr/{batch}_review_decisions.json').write_text(json.dumps(base,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

