# -*- coding: utf-8 -*-
import json
from pathlib import Path
p=Path('data/ocr/C345_348_review_decisions.json');d=json.loads(p.read_text(encoding='utf-8'))
d['corrections']=[dict(page=368,row=4,column=2,new='sɑ̱³³ k‘ɑ̱³³',reason='二读两元音下横细线可见，补记附标。'),dict(page=369,row=20,column=3,new='sɪ̱³³ p‘ɤ⁵⁵',reason='二读衬线I下短横补记。')]
for pg,r,c,msg in [(368,12,2,'末尾鼻音/小型大写元音组合字形编码未定，暂录候选。'),(369,12,1,'末尾鼻音与小型大写元音组合编码未定。'),(371,24,2,'第三音节原印仅x加21，照录不补元音；请人工复核原书排印。')]:d['specific_issues'].append(dict(page=pg,row=r,column=c,code='SOURCE_GLYPH_CHECK',message=msg))
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
