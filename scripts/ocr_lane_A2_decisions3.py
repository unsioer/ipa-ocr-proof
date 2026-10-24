# -*- coding: utf-8 -*-
import json
from pathlib import Path
x=json.loads(Path('data/ocr/C125_128_review_decisions.json').read_text(encoding='utf-8'));x['layout']={str(n):'verified' for n in range(180,184)};x['tone_needs_review']=[[180,4,1]]
x['corrections']=[dict(page=180,row=25,column=1,new='sᴀ²¹mie²¹tç[?]³³',reason='二读见末音节元音/尾部竖笔不宜确定为普通t；保留tç基字及局部[?]，不据同点补字。')]
x['specific_issues']=[]
for p,r,c,msg in [(180,4,1,'mi之后未见独立上标；保留原串mi不补调值。'),(180,9,1,'中间调213原印照录。'),(180,9,2,'中间调213原印照录。'),(180,10,1,'mi22与i33分开有两套调值，保持两音节不合并。'),(180,10,2,'mi22与i33分开有两套调值，保持两音节不合并。'),(180,13,1,'长串逐节复查，kd候选两笔组合、ʔa旧式元音编码待核，未据词义推补。'),(180,13,2,'长串逐节复看，ʔɒ33、p‘ɒ22、lɒ44按图保留，Unicode旧形待核。'),(181,9,1,'末调213照录，æ与r形附着对应待核。'),(181,17,1,'首调34原印照录。'),(181,17,3,'首调34原印照录。'),(182,16,1,'七音节长串已逐节复看，lu下标和成音节n下点可见，Unicode对应待核。'),(182,23,1,'a34原印照录，不按临近格改为33。'),(183,12,3,'首音节ᴀ上波形鼻化可见；pᴀ̃候选编码仍待核。')]:x['specific_issues'].append(dict(page=p,row=r,column=c,code='SOURCE_DETAIL_CHECK',message=msg))
x['policies']['legacy_glyphs']+='ʉ'
Path('data/ocr/C157_160_review_decisions.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
