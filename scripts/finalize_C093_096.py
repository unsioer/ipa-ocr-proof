# -*- coding: utf-8 -*-
from pathlib import Path
import json
root=Path(__file__).absolute().parents[1];p=root/'data/ocr/C093_096_review_decisions.json';d=json.loads(p.read_text(encoding='utf-8'));d['tone_needs_review']=['yndy2016-p0118-t01-r01-c03'];p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
s=(root/'scripts/finalize_ocr_batch.py').read_text(encoding='utf-8').replace('B001','C093_096').replace('for page in range(32, 36):','for page in range(116, 120):')
old="local = {Path(r['image']).stem: r for r in read_jsonl(DATA / 'ocr/C093_096_windows_ocr.jsonl')}"
new="local = {f'yndy2016-p{p:04}-t01-r{r:02}-c{c:02}': {'text':'','status':'not_run','reason':'Independent Windows OCR not run; empty OCR is not evidence of a source blank.'} for p,cols in [(116,4),(117,3),(118,4),(119,3)] for r in range(1,29) for c in range(1,cols+1)}"
assert old in s;s=s.replace(old,new)
old="tone_status='verified' if value else 'not_applicable'";assert old in s;s=s.replace(old,"tone_status=('needs_review' if r['record_id'] in decisions['tone_needs_review'] else 'verified') if value else 'not_applicable'")
exec(compile(s,str(root/'scripts/finalize_C093_096.py'),'exec'),{'__name__':'__main__','__file__':str(root/'scripts/finalize_C093_096.py')})
