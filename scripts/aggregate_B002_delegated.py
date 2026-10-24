"""Aggregate delegated PDFs37--43 only; never touches the GLM PDF36 or shared proof state."""
import csv,json,collections,hashlib
from pathlib import Path
from audit_B002_delegated import audit,ROOT

def main():
    result=audit(); rows=[]; revisions=[]
    for p in range(37,44):
        folder=ROOT/f'data/ocr/pages/p{p:04}'
        rows += [json.loads(s) for s in (folder/'cells.jsonl').read_text(encoding='utf-8-sig').splitlines() if s.strip()]
        revisions += [json.loads(s) for s in (folder/'revisions.jsonl').read_text(encoding='utf-8-sig').splitlines() if s.strip()]
    table=collections.OrderedDict();names={}
    for r in rows:
        names[r['dialect_id']]=r['dialect_name']
        word=table.setdefault(r['book_entry_id'],{'编号':r['book_entry_id'],'词汇':r['headword_raw']})
        word[r['dialect_id']]=r['agent_candidate']
    export=ROOT/'data/ocr/exports/batch-B002-delegated.csv'
    dids=sorted(names)
    with export.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['编号','词汇']+[names[d] for d in dids])
        for word in table.values(): w.writerow([word['编号'],word['词汇']]+[word[d] for d in dids])
    output=ROOT/'data/ocr/B002-delegated-cells.jsonl'
    output.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows),encoding='utf-8')
    result.update(source_blank=sum(not r['agent_candidate'] for r in rows),open_issues=sum(r.get('status')=='needs_review' for r in rows),diacritic_needs_review=sum(r['diacritic_status']=='needs_review' for r in rows),revisions=len(revisions),tone_status=dict(collections.Counter(r['tone_status'] for r in rows)),export_sha256=hashlib.sha256(export.read_bytes()).hexdigest(),aggregation_policy='Only PDFs37--43; no writes to PDF36, manual CSV, shared proof corpus or page plan.')
    (ROOT/'reports/ocr/B002-delegated-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':main()
