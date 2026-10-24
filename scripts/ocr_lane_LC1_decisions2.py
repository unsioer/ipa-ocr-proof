# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime, timezone, timedelta
d=json.loads(Path('data/ocr/D386_389_review_decisions.json').read_text(encoding='utf-8'))
d['review_date']=datetime.now(timezone(timedelta(hours=8))).isoformat()
d['corrections']=[dict(page=418,row=6,column=4,new='lɣ³³ti¹³lo³³t‘ɑ²¹ 或 gɣ⁵⁵gɣ³³lie¹³i³³dɣ⁵⁵',reason='二读并单格三倍原图确认第一读第二音节为13，初录33误。')]
for row,col in [(1,2),(1,3),(2,3)]:
 old={ (1,2):'kǫ³³',(1,3):'kǫ³³;t‘ɯ̠⁵⁵',(2,3):'kǫ³³'}[(row,col)]
 d['corrections'].append(dict(page=417,row=row,column=col,new=old.replace('ǫ','ǫ'),reason='二读可见o底逗钩形；改为显式组合候选以保留附标待核状态，非Unicode最终裁决。'))
d['tone_needs_review']=[[417,20,1],[418,20,1]]
d['specific_issues']=[]
for n,r,c,code,msg in [(417,20,1,'SOURCE_UNTONED_SEGMENT','原印首sa无可见数字，括注内三音节另有调值，照录。'),(418,20,1,'SOURCE_TONE_MISSING','原书此格k‘u下波形清楚但未见调数字，禁止从邻列补55。'),(418,6,4,'LONG_READING_CHECK','两长串独立读、或字均保留；二读另用原图三倍单格核13调。'),(418,24,3,'LONG_READING_CHECK','五音节长串逐节二读，保留原串。'),(417,9,3,'SOURCE_THREE_DIGIT_TONE','原印213照录。'),(420,9,1,'SOURCE_THREE_DIGIT_TONE','原印213照录。'),(420,9,3,'SOURCE_THREE_DIGIT_TONE','原印213照录。')]:
 d['specific_issues'].append(dict(page=n,row=r,column=c,code=code,message=msg))
for r in [16,17,19,20,28]:
 for c in range(1,5):
  if (r==16 and c==1) or r!=16 or c>1:d['specific_issues'].append(dict(page=418,row=r,column=c,code='SOURCE_UNDER_MARK',message='元音下短波/弧形可见，暂以U+0330保存，确切符号待人工或符号册。'))
Path('data/ocr/D394_397_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
