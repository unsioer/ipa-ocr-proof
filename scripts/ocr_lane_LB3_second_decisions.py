# -*- coding: utf-8 -*-
import json,csv
from pathlib import Path
from datetime import datetime,timezone,timedelta
base=json.loads(Path('data/ocr/D430_433_review_decisions.json').read_text(encoding='utf8'))
base.update(review_date=datetime.now(timezone(timedelta(hours=8))).isoformat(),specific_issues=[],tone_needs_review=[])
fix=[(465,1,3,'de̠²¹; ʑi⁵⁵'),(465,7,2,'ʐo⁵¹'),(465,19,2,'go̠²¹'),(466,3,1,'n̠i²¹'),(466,5,2,'bɯ⁵⁵'),(467,12,2,'çi̠³³'),(468,2,3,'kɔ³³ŋə̠⁵⁵'),(468,3,3,'nə̠⁵⁵'),(468,16,2,'ʔly³³tsɪ²¹'),(468,16,4,'ʔnu̠²¹ca²¹ti⁵⁵ʔnu̠²¹ca²¹ta²¹pi⁵⁵'),(468,23,2,'va⁵⁵dʑi̠²¹')]
rows={(int(r['pdf_page']),int(r['dialect_id'])):r for r in csv.DictReader(Path('data/ocr/D442_445_visual_readings.tsv').open(encoding='utf8'),delimiter='\t')}
base['corrections']=[dict(page=n,row=r,column=c,new=v,reason='第二遍实际全片检查：补首读遗漏下横；原始TSV保留。') for n,r,c,v in fix if rows[n,r][f'c{c}']!=v]
for n,r,c,msg,code in [(466,9,1,'原印213三位调，照录。','SOURCE_THREE_DIGIT_TONE'),(468,9,2,'原印213三位调，照录。','SOURCE_THREE_DIGIT_TONE'),(468,16,4,'原格长串含两遍ʔnu及多个调值；全部照录，语音字形/分词仍需人工核查。','LONG_READING_CHECK')]:
 base['specific_issues'].append(dict(page=n,row=r,column=c,code=code,message=msg))
Path('data/ocr/D442_445_review_decisions.json').write_text(json.dumps(base,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
