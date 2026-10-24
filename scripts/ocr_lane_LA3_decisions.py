# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime,timezone,timedelta
batch='D426_429'
p=Path(f'data/ocr/{batch}_headwords.json');m=json.loads(p.read_text(encoding='utf8'));m[3]['words'][2]='掏';p.write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf8')
d=json.loads(Path('data/ocr/D414_417_review_decisions.json').read_text(encoding='utf8'))
d.update(reviewer='agent:Codex-LA3',review_date=datetime.now(timezone(timedelta(hours=8))).isoformat(),corrections=[],specific_issues=[],tone_needs_review=[])
for page,row,col,new,why in [(451,1,1,'fə̱³³','二读可见schwa下横，补初读漏附标。'),(451,2,1,'fə̱³³','二读可见schwa下横，补初读漏附标。'),(451,15,1,'fə̱⁵⁵','二读可见schwa下横，补初读漏附标。'),(452,28,3,'vü⁵⁵','原预组合元音双点形保留，状态待符号册。')]:
 if page==452:continue
 d['corrections'].append(dict(page=page,row=row,column=col,new=new,reason=why))
for page,row,col,msg in [(451,9,2,'原印三位调值213照录。'),(452,9,4,'原印三位调值213照录。'),(451,16,1,'卷曲问号形初始字形暂记ʔ，具体原书符号待符号册。'),(452,3,1,'声母形似带钩h后撇号，暂记ɦ‘，精确对应待核。'),(449,20,2,'或后卷曲字形暂记ʐɭ，精确对应待核。')]:d['specific_issues'].append(dict(page=page,row=row,column=col,code='SOURCE_GLYPH_OR_TONE_CHECK',message=msg))
Path(f'data/ocr/{batch}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
