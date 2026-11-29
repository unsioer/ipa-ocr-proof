# -*- coding: utf-8 -*-
"""Mine confirmed Codex syllable differences and locate unconfirmed analogues.

No replacements are applied. Evidence patterns are hypotheses for visual review.
"""
import argparse
import collections
import csv
import hashlib
import json
import re
import unicodedata as ud
from pathlib import Path
from evaluate_confirmed import align, compare, tokens, write_csv
from postprocess_ipa import postprocess
from proof_accounts import add_database_argument, is_mysql_database, read_review_snapshot

ROOT=Path(__file__).absolute().parents[1]
SOURCE=ROOT/'deliverables/人工确认_20261112_模式核查快照/已确认词汇.csv'
OUT=ROOT/'data/targeted_reviews/pattern-20261112-v2'
REPORT=ROOT/'reports/pattern-review-20261112-v2'
SYLLABLE=re.compile(r"[A-Za-z\u00c0-\u02ff\u1d00-\u1dbf\u0300-\u03ff‘’'ʼ]+[¹²³⁴⁵⁰⁶⁷⁸⁹]+")


def syllables(text):
    return [dict(text=m.group(),body=re.sub('[¹²³⁴⁵⁰⁶⁷⁸⁹]+$','',m.group()),span=list(m.span())) for m in SYLLABLE.finditer(text)]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    add_database_argument(parser)
    args=parser.parse_args()
    latest,drafts=read_review_snapshot(args.database)
    OUT.mkdir(parents=True,exist_ok=False);REPORT.mkdir(exist_ok=True)
    rows=list(csv.DictReader(SOURCE.open(encoding='utf-8-sig')))
    patterns=collections.defaultdict(lambda:dict(count=0,dialects=collections.Counter(),examples=[]))
    author_counts=collections.Counter();certain=changed=0
    for r in rows:
        author_counts[r['识别者']]+=1
        if r['人工存疑']=='True' or '/?' in r['人工识别结果'] or '[?]' in r['人工识别结果'] or not r['识别者'].startswith('agent:Codex'):continue
        certain+=1
        reference=ud.normalize('NFD',r['人工识别结果']);hyp=ud.normalize('NFD',r['后处理后结果'])
        _,errors=compare(reference,hyp);changed+=bool(errors)
        a=syllables(reference);b=syllables(hyp)
        for ref,hypothesis in align([s['text'] for s in a],[s['text'] for s in b]):
            if ref is None or hypothesis is None or ref==hypothesis:continue
            good=re.sub('[¹²³⁴⁵⁰⁶⁷⁸⁹]+$','',ref);bad=re.sub('[¹²³⁴⁵⁰⁶⁷⁸⁹]+$','',hypothesis)
            if good==bad:continue
            key=(bad,good);p=patterns[key];p['count']+=1;p['dialects'][r['调查点编号']]+=1
            p['examples'].append(dict(record_id=r['record_id'],agent=hypothesis,human=ref,dialect_id=r['调查点编号']))
    pattern_rows=[];by_body=collections.defaultdict(list)
    for i,((bad,good),p) in enumerate(sorted(patterns.items(),key=lambda item:(-item[1]['count'],item[0]))):
        item=dict(pattern_id=f'P{i+1:03}',agent_body=bad,human_body=good,**p);pattern_rows.append(item)
        # Two observed instances are required for the first production queue.
        if p['count']>=2:by_body[bad].append(item)
    review_raw=json.dumps([latest,drafts],ensure_ascii=False,sort_keys=True).encode('utf-8')
    queue=[];scanned=excluded_confirmed=0
    corpus=ROOT/'data/proof/corpus.jsonl'
    for line in corpus.open(encoding='utf-8'):
        if not line.strip():continue
        r=json.loads(line);scanned+=1;event=latest.get(r['record_id']);valid=event and event['base_fingerprint']==r['base_fingerprint']
        if valid:excluded_confirmed+=1;continue
        if r.get('dialect_association_status')=='not_asserted_source_position_only':continue
        current=postprocess(r['base_value'],r.get('dialect_id'))['value']
        has_draft=r['base_fingerprint'] in drafts.get(r['record_id'],{}).values()
        matches=[]
        for s in syllables(ud.normalize('NFD',current)):
            for p in by_body.get(s['body'],[]):
                same=p['dialects'].get(r.get('dialect_id'),0)
                matches.append(dict(pattern_id=p['pattern_id'],syllable=s['text'],span_nfd=s['span'],suggested_body=p['human_body'],support=p['count'],same_dialect_support=same))
        if not matches:continue
        # Same-point repetition precedes global frequency; no automatic verdict.
        risk=max(100*m['same_dialect_support']+m['support'] for m in matches)+min(len(matches),5)
        queue.append(dict(record_id=r['record_id'],book_entry_id=r['book_entry_id'],pdf_page=r['pdf_page'],printed_page=r.get('printed_page'),dialect_id=r.get('dialect_id'),dialect_name=r.get('dialect_name'),headword=r['headword_raw'],base_fingerprint=r['base_fingerprint'],expected_revision=None,current_value=current,base_value=r['base_value'],has_manual_draft=has_draft,risk_score=risk,matches=matches,crop_path=r['crop_path'],page_image=r['page_image'],bbox_image=r.get('bbox_image'),polygon_image=r.get('polygon_image'),layout_status=r.get('layout_status'),issues=r.get('issues',[])))
    queue.sort(key=lambda r:(-r['risk_score'],r['pdf_page'],r['record_id']))
    (OUT/'patterns.json').write_text(json.dumps(pattern_rows,ensure_ascii=False,indent=2),encoding='utf-8')
    (OUT/'queue.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in queue),encoding='utf-8')
    # Initial visual batch: diversify patterns and pages, at most 3 per page/pattern.
    first=[];page_pattern=collections.Counter()
    for r in queue:
        key=(r['pdf_page'],r['matches'][0]['pattern_id'])
        if page_pattern[key]>=3 or r['has_manual_draft']:continue
        first.append(r);page_pattern[key]+=1
        if len(first)==48:break
    (OUT/'batch001.json').write_text(json.dumps(first,ensure_ascii=False,indent=2),encoding='utf-8')
    write_csv(REPORT/'音节混淆模式.csv',[dict(pattern_id=p['pattern_id'],agent_body=p['agent_body'],human_body=p['human_body'],count=p['count'],dialects=json.dumps(p['dialects'],ensure_ascii=False),examples=json.dumps(p['examples'],ensure_ascii=False)) for p in pattern_rows],['pattern_id','agent_body','human_body','count','dialects','examples'])
    summary=dict(confirmed_export_records=len(rows),uncertain=sum(r['人工存疑']=='True' for r in rows),authors=author_counts,codex_certain_records=certain,codex_changed_records=changed,syllable_patterns=len(patterns),distinct_risky_bodies=len(by_body),repeated_pattern_pairs=sum(p['count']>=2 for p in pattern_rows),corpus_records=scanned,excluded_current_confirmations=excluded_confirmed,queued_cells=len(queue),batch001_cells=len(first),reference_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),reviews_sha256=hashlib.sha256(review_raw).hexdigest(),policy='Same erroneous syllable bodies (tone-independent) observed twice in Codex confirmed differences; ranking hypothesis only, not replacements. Tone-only errors, missing full syllables and unseen patterns excluded from this queue. Current human confirmations skipped; latest source fingerprint checked. NFD offsets are not raw-string offsets.')
    summary['review_source']='mysql' if is_mysql_database(args.database) else 'sqlite'
    (OUT/'manifest.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    (REPORT/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False))


if __name__=='__main__':main()
