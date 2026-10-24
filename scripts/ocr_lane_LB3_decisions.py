# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime,timezone,timedelta
p=Path('data/ocr/D430_433_review_decisions.json')
base=json.loads(Path('data/ocr/D414_417_review_decisions.json').read_text(encoding='utf8'))
base.update(reviewer='agent:Codex-LB3',review_date=datetime.now(timezone(timedelta(hours=8))).isoformat(),specific_issues=[],tone_needs_review=[])
fix=[(453,1,3,'tɯ̠³³; t‘ɯ³³'),(453,7,2,'tʂo⁵¹'),(453,10,3,'ŋᴀ̠²¹'),(454,7,4,'ʔə³³tʂu³³'),(454,10,4,'ŋɯ³³tsɛ̠³³'),(455,1,1,'tʂ‘ɑ̠⁵⁵'),(455,1,2,'tʂ‘ɑ̠²¹'),(456,13,4,'go⁴⁴lɪ̠²¹')]
# Corrections only where the saved first reading differs.
import csv
rows={(int(r['pdf_page']),int(r['dialect_id'])):r for r in csv.DictReader(Path('data/ocr/D430_433_visual_readings.tsv').open(encoding='utf8'),delimiter='\t')}
base['corrections']=[dict(page=n,row=r,column=c,new=v,reason='第二遍实际放大片对照，修正初读字形/漏下横；初稿另存。') for n,r,c,v in fix if rows[n,r][f'c{c}']!=v]
for n,r,c,msg in [(453,9,1,'原印213三位调，照录不自动改。'),(456,4,1,'首辅音卷曲字形暂记tʅ，精确编码待符号册。')]:
 base['specific_issues'].append(dict(page=n,row=r,column=c,code='SOURCE_THREE_DIGIT_TONE' if n==453 else 'SOURCE_GLYPH_CHECK',message=msg))
p.write_text(json.dumps(base,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
