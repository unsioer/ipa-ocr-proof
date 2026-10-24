# -*- coding: utf-8 -*-
import json
from pathlib import Path
x=json.loads(Path('data/ocr/C093_096_review_decisions.json').read_text(encoding='utf-8'))
x.update(reviewer='agent:Codex-lane_A2-multimodal',review_date='2026-10-24',scope='Actually viewed four original embedded pages, four overlays and all sixteen seven-row review sheets; after preserving all 112 initial TSV rows re-viewed all sixteen sheets for second inspection of tones, marks, blanks, long strings and boundaries. Agent review only; provisional glyph encoding remains open.',layout={str(n):'verified' for n in range(148,152)},corrections=[dict(page=148,row=16,column=4,new='t‘uoŋ²¹tsɿ⁵⁵cɑ³³',reason='二读确认首音节中间元音为o形，保留旧式字形编码待核。')],specific_issues=[],tone_needs_review=[])
# No material change here: initial preserves this same reading, so exclude identical correction.
x['corrections']=[]
for p,r,c,msg in [(148,9,2,'原图上标213照录，三位调值不改为两位。'),(150,9,3,'原图中间音节调值213照录；ppæ及r形附着编码待核。'),(151,6,3,'原图末调34照录，不按参考表改值。'),(149,8,1,'首音节旧式侧音字形以tɬɒ候选，精确编码未定。'),(149,8,2,'末音节旧式侧音字形以ɬɒ候选，精确编码未定。'),(151,16,3,'长串已逐音节复看：ɑ55-suɑŋ33-sɑ55-m21-pu33-dzɪ55；旧形及下标编码待核。')]:x['specific_issues'].append(dict(page=p,row=r,column=c,code='SOURCE_DETAIL_CHECK',message=msg))
x['policies']['legacy_glyphs']+='ʅɪãz'
Path('data/ocr/C125_128_review_decisions.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
