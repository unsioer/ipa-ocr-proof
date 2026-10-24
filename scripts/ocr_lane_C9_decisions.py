# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime
b='C301_304';base=json.loads(Path('data/ocr/C293_296_review_decisions.json').read_text(encoding='utf8'))
d=dict(reviewer='agent:Codex-C9',review_date=datetime.now().astimezone().isoformat(),scope='Actual four original pages and overlays; all 16 seven-row sheets initially read, TSV saved then all 16 actually viewed again for second inspection.',policies=base['policies'],corrections=[dict(page=326,row=6,column=1,new='ndɣ³³',reason='二读确认末元音为旧式ɣ形，初稿已同形；此项不应生成修订')],specific_issues=[],tone_needs_review=[])
d['corrections']=[]
for p,r,c,msg in [(325,2,1,'原印调值333照录，不改成33。'),(325,5,2,'原印调值34照录。'),(327,4,1,'tl连写并卷曲字形暂记tʅ；需符号册核编码。'),(324,28,1,'点形下附标暂以ḷ保存，基字及附标编码仍需人工。')]:d['specific_issues'].append(dict(page=p,row=r,column=c,code='SOURCE_GLYPH_OR_TONE_CHECK',message=msg))
Path(f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
