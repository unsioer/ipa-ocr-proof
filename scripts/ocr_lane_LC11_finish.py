# -*- coding:utf-8 -*-
from pathlib import Path
import json,datetime
D=Path('data/ocr');now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
p=D/'D618_621_review_decisions.json'
d=json.loads((D/'D606_609_review_decisions.json').read_text(encoding='utf8'));d['review_date']=now;d['corrections']=[dict(page=641,row=21,column=2,new='mɤ³³le³³lʌ²¹',reason='二读首音节为ɤ形，初读v误读；保留初读原串与旧式元音疑点。'),dict(page=644,row=12,column=1,new='biᴀ¹³ts‘ɛ̠²¹',reason='二读末元音下横可见，补初读漏失附标，编码仍待核。')];d['specific_issues']=[dict(page=643,row=3,column=3,code='SOURCE_THREE_DIGIT_TONE',message='图中调值555照录，不自动改55。'),*[dict(page=643,row=9,column=c,code='SOURCE_THREE_DIGIT_TONE',message='原印213照录。') for c in [1,2]],*[dict(page=644,row=9,column=c,code='SOURCE_THREE_DIGIT_TONE',message='原印213照录。') for c in [1,3]]];p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
# Headword-only revision keeps record IDs and cell candidates unchanged.
p=D/'D606_609_headwords.json';m=json.loads(p.read_text(encoding='utf8'));old=m[0]['words'][0];new='潲（雨潲进来）';m[0]['words'][0]=new;p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p=D/'pages/p0629/manifest.json';m=json.loads(p.read_text(encoding='utf8'));m['words'][0]=new;m['headword_review']={'status':'needs_review','reason':'页头放大右部似禾+肖，暂记潲，不支持初读渗；放大不增加原有像素，仍待人工确认。','evidence':'derived/ocr/p0629/header-detail.png','reviewer':'agent:Codex-LC11; agent:Codex-coordinator','review_date':now};p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p=D/'D606_609_headword_revisions.jsonl';p.write_text(json.dumps(dict(book_entry_id='606-1',old_value=old,new_value=new,reason=m['headword_review']['reason'],evidence=m['headword_review']['evidence'],reviewer='agent:Codex-LC11',review_date=now,status='needs_review'),ensure_ascii=False)+'\n',encoding='utf8')
p=D/'pages/p0629/cells_initial.jsonl';rs=[json.loads(l) for l in p.read_text(encoding='utf8').splitlines()];[r.update(headword_raw=new) for r in rs if r['word_column']==1];p.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rs),encoding='utf8')
p=D/'D606_609_review_decisions.json';d=json.loads(p.read_text(encoding='utf8'));d['specific_issues'] +=[dict(page=629,row=r,column=1,code='HEADWORD_GLYPH_CHECK',message='头词原字及括注同字暂读潲（右部似禾+肖），与初读渗不同，保留原值及独立头词修订，待人工确认。') for r in range(1,29)];p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p=D/'pages/p0629/headwords.csv';s=p.read_text(encoding='utf-8-sig').replace(old,new);p.write_text(s,encoding='utf-8-sig')
