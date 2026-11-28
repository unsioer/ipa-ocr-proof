# -*- coding: utf-8 -*-
"""Select a diverse second visual batch while respecting live manual edits."""
import argparse,collections,json
from pathlib import Path
from proof_accounts import add_database_argument, read_review_snapshot

ROOT=Path(__file__).absolute().parents[1]
folder=ROOT/'data/targeted_reviews/pattern-20261112'
done={r['record_id'] for r in json.loads((folder/'batch001.json').read_text(encoding='utf-8'))}
parser=argparse.ArgumentParser(description=__doc__)
add_database_argument(parser)
latest,drafts=read_review_snapshot(parser.parse_args().database)
with (ROOT/'data/proof/corpus.jsonl').open(encoding='utf-8') as source:
    fingerprints={r['record_id']:r['base_fingerprint'] for r in map(json.loads,source)}
selected=[];counts=collections.Counter()
for line in (folder/'queue.jsonl').read_text(encoding='utf-8').splitlines():
    r=json.loads(line);rid=r['record_id'];event=latest.get(rid)
    fingerprint=r['base_fingerprint']
    if rid in done or fingerprints.get(rid)!=fingerprint:continue
    if fingerprint in drafts.get(rid,{}).values() or event and event['base_fingerprint']==fingerprint:continue
    primary=max(r['matches'],key=lambda m:100*m['same_dialect_support']+m['support'])
    if primary['pattern_id']=='P001' or counts[primary['pattern_id']]>=2:continue
    selected.append(r);counts[primary['pattern_id']]+=1
    if len(selected)==24:break
p=folder/'batch002.json'
if p.exists():raise FileExistsError(p)
p.write_text(json.dumps(selected,ensure_ascii=False,indent=2),encoding='utf-8')
for i,r in enumerate(selected,1):print(i,r['record_id'],r['current_value'],[(m['syllable'],m['suggested_body'],m['same_dialect_support']) for m in r['matches']])
