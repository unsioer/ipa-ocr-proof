# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime,timezone,timedelta
b='D546_549';d=json.loads(Path('data/ocr/D538_541_review_decisions.json').read_text(encoding='utf8'))
d.update(review_date=datetime.now(timezone(timedelta(hours=8))).isoformat(),corrections=[],specific_issues=[],tone_needs_review=[[571,18,3]])
for p,r,c,new,reason in [(570,9,2,'vei̠²¹lõ²¹','二读原图鼻化附标位于o上，初稿把附标接在o之后的同一字素串不变，改预组合候选仅为本格视觉候选；原稿仍保留。'),(571,17,1,'ʂu⁵⁵dzɪ⁵³','二读末元音衬线小型大写I暂拟ɪ，初稿同字形保留不改。')]:
 # Only actual candidate changes get a revision.
 import csv
 rows=list(csv.DictReader(Path(f'data/ocr/{b}_visual_readings.tsv').open(encoding='utf8'),delimiter='\t'))
 old=next(a for a in rows if int(a['pdf_page'])==p and int(a['dialect_id'])==r)[f'c{c}']
 if old!=new:d['corrections'].append(dict(page=p,row=r,column=c,new=new,reason=reason))
# Do not normalize nasalized source string as an editorial change; keep original candidate.
d['corrections']=[]
for p,r,c,msg in [(571,18,3,'上标仅见单数字3，照录，未补成33。'),(572,4,3,'首音节竖划/弯尾辅音与其后元音边界不定，暂拟ɦɪ‘ɪ，待人工看原裁片。'),(572,9,2,'原印末尾c形小字与ᴀ的关系未定，暂保留c，不按音系删除。'),(572,11,4,'元音有中穿横线，暂拟ʉ，待符号册。'),(569,24,2,'原印首辅音带横穿竖划，暂拟ɬ；并非漏掉的语言点。'),(570,9,2,'o上鼻化已对图，保留初稿组合串不作Unicode归一化。'),(570,9,1,'原印三位213照录；首辅音横穿竖划暂拟ɬ。'),(569,9,3,'原印三位213照录。'),(571,9,2,'原印三位213照录。'),(572,9,3,'原印双处三位调与叠加鼻化/下横照录，附着待核。')]:d['specific_issues'].append(dict(page=p,row=r,column=c,code='SOURCE_GLYPH_CHECK',message=msg))
# Explicit second-read omissions, preserving initial TSV.
for p,r,c,new,reason in [(570,18,4,'tɕɪ⁵⁵bi̠²¹','二读末i下短横可见，补初读漏附标。'),(572,20,3,'se¹³ŋ̣⁵⁵ɡɑ⁵⁵','二读独立鼻音下可见点形，补初读漏附标；对应成音节记号待符号册。')]:d['corrections'].append(dict(page=p,row=r,column=c,new=new,reason=reason))
Path(f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
