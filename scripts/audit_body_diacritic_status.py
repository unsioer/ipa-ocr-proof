# -*- coding: utf-8 -*-
import json,unicodedata
from pathlib import Path
root=Path('.').absolute();p=root/'data/ocr/runs/body021-376/cells.jsonl'
issues=[]
for line in p.read_text(encoding='utf-8').splitlines():
 r=json.loads(line);v=r['agent_candidate']; pre=[c for c in v if c!='ç' and not unicodedata.combining(c) and any(unicodedata.combining(n) for n in unicodedata.normalize('NFD',c))]
 source_status=r.get('source_review_status',{}).get('diacritic_status',r['diacritic_status'])
 if pre and source_status=='not_applicable':issues.append(dict(record_id=r['record_id'],raw=v,precomposed_chars=pre,source_status=source_status,current_status=r['diacritic_status'],code='PRECOMPOSED_DIACRITIC_STATUS_REVIEW'))
out=root/'data/ocr/runs/body021-376/diacritic-status-gaps.jsonl';out.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in issues),encoding='utf-8')
print(json.dumps({'status_gaps':len(issues),'examples':issues[:8]},ensure_ascii=False))
