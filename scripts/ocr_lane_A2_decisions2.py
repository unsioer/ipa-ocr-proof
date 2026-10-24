# -*- coding: utf-8 -*-
import json
from pathlib import Path
x=json.loads(Path('data/ocr/C125_128_review_decisions.json').read_text(encoding='utf-8'));x['layout']={str(n):'verified' for n in range(152,156)};x['corrections']=[];x['tone_needs_review']=[[152,13,3]]
x['specific_issues']=[]
for p,r,c,msg in [(152,13,3,'原图首调可见221三位连排，照录并留tone needs_review，不自动缩为21。'),(152,9,2,'原印末调213照录。'),(152,9,3,'原印末调213照录。'),(152,17,2,'原印中调34照录。'),(153,9,1,'四音节原串及末213完整保留。'),(153,9,3,'原印首调213照录。'),(153,11,1,'长串已逐节复看，保留ɛi55-sɛ33-dzɛ22-lɪ21-go22-sɛ33-dzɛ22；旧形编码待核。'),(154,9,4,'末音节鼻化形与下横均可见，候选hõ̠213，Unicode附着待核。'),(154,17,3,'原印末调34照录。'),(155,19,3,'末音节ʔl为候选；竖笔是否旧式元音不能确定，不凭邻点补字。'),(155,23,2,'原书ts和ɣ间留空、未见送气撇，保留未送气候选。'),(155,28,3,'末音节竖笔下点可见，暂记ḷ，精确旧式元音/下点编码未定。')]:x['specific_issues'].append(dict(page=p,row=r,column=c,code='SOURCE_DETAIL_CHECK',message=msg))
Path('data/ocr/C129_132_review_decisions.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
