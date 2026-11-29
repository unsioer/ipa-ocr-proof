# -*- coding: utf-8 -*-
"""Import reviewed suggestions into a separate append-only proof AI layer."""
import argparse,hashlib,json,os
from pathlib import Path
from postprocess_ipa import postprocess
from proof_accounts import add_database_argument, is_mysql_database, read_review_snapshot

ROOT=Path(__file__).absolute().parents[1]
folder=ROOT/'data/targeted_reviews/pattern-20261112'
path=ROOT/'data/proof/ai-revisions.jsonl'
existing={}
if path.exists():
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.strip():
            r=json.loads(line);existing[r['revision']]=r
parser=argparse.ArgumentParser(description=__doc__)
add_database_argument(parser)
args=parser.parse_args()
decisions=[]
for batch in ['batch001','batch002']:
    source=folder/(batch+'-agent-reviews.jsonl')
    for line in source.read_text(encoding='utf-8').splitlines():
        r=json.loads(line)
        if r['outcome']=='correction_proposed':r['decision_file']=str(source.relative_to(ROOT));decisions.append(r)
wanted={r['record_id'] for r in decisions};records={}
for line in (ROOT/'data/proof/corpus.jsonl').open(encoding='utf-8'):
    r=json.loads(line)
    if r['record_id'] in wanted:records[r['record_id']]=r
audit=[];events=[]
latest,drafts=read_review_snapshot(args.database)
for d in decisions:
    rid=d['record_id'];r=records[rid];eid='ai-pattern-'+hashlib.sha256((rid+'\0'+d['old_value']+'\0'+d['proposed_value']+'\0'+d['crop_sha256']).encode()).hexdigest()
    reason=None
    if eid in existing:reason='already_imported'
    elif r['base_fingerprint']!=d['base_fingerprint']:reason='source_changed'
    elif rid in latest or rid in drafts:reason='human_review_present_preserved'
    elif postprocess(r['base_value'],r.get('dialect_id'))['value']!=d['old_value']:reason='current_value_changed'
    elif r.get('postprocessed_value',r['base_value'])!=d['old_value']:reason='corpus_postprocessing_differs_rebuild_before_import'
    elif hashlib.sha256((ROOT/d['crop_path']).read_bytes()).hexdigest()!=d['crop_sha256']:reason='image_changed'
    if reason:audit.append(dict(record_id=rid,status=reason));continue
    event=dict(record_id=rid,revision=eid,base_fingerprint=r['base_fingerprint'],old_value=d['old_value'],value=d['proposed_value'],
        timestamp=d['reviewed_at'],reviewer=d['reviewer'],reviewed_by='agent',action='ai_revision',human_confirmed=False,
        review_scope=d['review_scope'],full_cell_verified=False,note='；'.join(d['reason']) if isinstance(d['reason'],list) else d['reason'],
        additional_issue=d.get('additional_issue',''),evidence=dict(decision_file=d['decision_file'],crop_path=d['crop_path'],crop_sha256=d['crop_sha256'],pdf_page=d['pdf_page'],bbox_image=d['bbox_image'],page_image=d['page_image']),
        text_status='unreviewed',diacritic_status='needs_review' if d.get('additional_issue') else 'unreviewed',tone_status='unreviewed')
    events.append(event);audit.append(dict(record_id=rid,status='imported',revision=eid))
if events:
    with path.open('a',encoding='utf-8',newline='\n') as f:
        for e in events:f.write(json.dumps(e,ensure_ascii=False)+'\n')
        f.flush();os.fsync(f.fileno())
report=dict(proposals=len(decisions),imported=len(events),records=audit,review_source='mysql' if is_mysql_database(args.database) else 'sqlite',policy='AI defaults only, human values win, never count as human confirmation')
out=ROOT/'reports/pattern-review-20261112/ai-import.json'
if out.exists():out=out.with_name('ai-import-recheck.json')
out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(dict(proposals=len(decisions),imported=len(events),skipped=len(audit)-len(events),review_source=report['review_source'])))
