# -*- coding: utf-8 -*-
"""Consolidate checked segments and audit current source fingerprints."""
import argparse,collections,hashlib,json
from pathlib import Path
from evaluate_confirmed import write_csv
from proof_accounts import add_database_argument, is_mysql_database, read_review_snapshot

ROOT=Path(__file__).absolute().parents[1]
old=ROOT/'data/targeted_reviews/pattern-20261112'
current=ROOT/'data/targeted_reviews/pattern-20261112-v2'
report=ROOT/'reports/pattern-review-20261112'
decisions=[]
for batch in ['batch001','batch002']:
    for line in (old/(batch+'-agent-reviews.jsonl')).read_text(encoding='utf-8').splitlines():
        r=json.loads(line);r['batch']=batch;decisions.append(r)
ids={r['record_id'] for r in decisions};assert len(ids)==72
parser=argparse.ArgumentParser(description=__doc__)
add_database_argument(parser)
database_path=parser.parse_args().database
latest,drafts=read_review_snapshot(database_path)
review_source='mysql' if is_mysql_database(database_path) else 'sqlite'
review_sha=hashlib.sha256(json.dumps([latest,drafts],ensure_ascii=False,sort_keys=True).encode('utf-8')).hexdigest()
source={};fingerprints={}
for line in (ROOT/'data/proof/corpus.jsonl').open(encoding='utf-8'):
    r=json.loads(line)
    fingerprints[r['record_id']]=r['base_fingerprint']
    if r['record_id'] in ids:source[r['record_id']]=r
flat=[];stale=[]
for d in decisions:
    rid=d['record_id'];r=source[rid];assert d['crop_sha256']==hashlib.sha256((ROOT/d['crop_path']).read_bytes()).hexdigest()
    event=latest.get(rid)
    fingerprint=r['base_fingerprint']
    conflict=fingerprint!=d['base_fingerprint'] or fingerprint in drafts.get(rid,{}).values() or (event.get('revision') if event and event['base_fingerprint']==fingerprint else None)!=d['expected_revision']
    if conflict:stale.append(rid)
    flat.append(dict(batch=d['batch'],record_id=rid,编号=r['book_entry_id'],词目=r['headword_raw'],调查点=r.get('dialect_name'),PDF页=d['pdf_page'],印刷页=d['printed_page'],outcome=d['outcome'],old_value=d['old_value'],proposed_value=d['proposed_value'],scope=json.dumps(d['review_scope'],ensure_ascii=False),reason=json.dumps(d['reason'],ensure_ascii=False),additional_issue=d.get('additional_issue',''),crop_path=d['crop_path'],crop_sha256=d['crop_sha256'],bbox=json.dumps(d['bbox_image']),base_fingerprint=d['base_fingerprint'],expected_revision=d['expected_revision'],stale_since_review=conflict,full_cell_verified=False))
write_csv(report/'逐格核查.csv',flat,list(flat[0]))
write_csv(report/'建议修订.csv',[r for r in flat if r['outcome']=='correction_proposed'],list(flat[0]))
remaining=[];in_queue=0
for line in (current/'queue.jsonl').read_text(encoding='utf-8').splitlines():
    r=json.loads(line);rid=r['record_id']
    if rid in ids:in_queue+=1;continue
    e=latest.get(rid)
    fingerprint=r['base_fingerprint']
    if fingerprints.get(rid)!=fingerprint:continue
    if fingerprint in drafts.get(rid,{}).values() or e and e['base_fingerprint']==fingerprint:continue
    remaining.append(r)
(current/'remaining-queue.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in remaining),encoding='utf-8')
manifest=json.loads((current/'manifest.json').read_text(encoding='utf-8'));patterns=json.loads((current/'patterns.json').read_text(encoding='utf-8'))
# Correct the earlier descriptive counter names without changing queue contents.
manifest.pop('patterns_with_two_examples',None)
manifest['distinct_risky_bodies']=len({p['agent_body'] for p in patterns if p['count']>=2})
manifest['repeated_pattern_pairs']=sum(p['count']>=2 for p in patterns)
(current/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
summary=dict(**manifest,checked_cells=72,outcomes=dict(collections.Counter(d['outcome'] for d in decisions)),full_cells_verified=0,human_confirmations_added=0,checked_cells_in_corrected_queue=in_queue,remaining_cells=len(remaining),stale_decisions=stale,latest_review_source=review_source,latest_reviews_sha256=review_sha,reviews_unchanged_since_snapshot=review_sha==manifest['reviews_sha256'] if manifest.get('review_source')==review_source else None)
(report/'audit.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# 人工修订驱动的全书目标音节核查','', '以2026-11-12冻结的1204条非空人工确认记录为依据，8条人工存疑不用于归纳确定模式；另19条空白确认不在非空导出内。剔除32条GLM署名记录后，Codex确定样本1164条，285条存在字符差异。模型精确版本未逐条记录，不能把全部历史署名强称纯GPT-6.1-Sol裸输出。', '', f"完整音节体得到222种差异对，其中重复至少两次的差异对{manifest['repeated_pattern_pairs']}种、涉及{manifest['distinct_risky_bodies']}种旧音节体。忽略调值，仅匹配重复旧音节体，在78876格中排除1223条有效人工确认，生成11982格候选。候选不是已认定错误。", '', '## 本次对图范围与结果','', '已看6张整格切片联系表，并对u/ɯ重点查看3张额外细节联系表；共72格目标音节。检查原始像素切片的放大显示，不声称恢复原扫描细节。', '', '| 结论 | 格数 |','|---|---:|','| 有局部更正建议 |31|','| 目标片段保留原值 |35|','| 未能裁决，保留疑点 |6|', '', '没有将这些局部核查记作整格已核，没有新增人工确认，没有覆盖原OCR、人工工作CSV或网页reviews.jsonl。需要其他音节/附标复核的情况保留在additional_issue。建议修订仍是agent对图候选，应用前须重新核验来源指纹和人工修订号。', '', '首批常见更正：12格ɣu→ɣɯ，3格lɤ→ly（与前项重叠），2格mer→mɛr、1格ʑi→ʐi；第二批覆盖更多z系、ɿ/ɪ、mɤ/mʏ、ə儿化及送气反例，详见逐格记录。', '', '**重要反例**：同一调查点的ɣu也确实存在普通u，ɑ也不能都改成ᴀ，ɦo不能凭模式补送气，t‘u也不能凭同点以往修订改ʈ‘u。没有新增全局替换规则。', '', '## 文件与定位','', '- [72格核查明细](逐格核查.csv)，UTF-8 BOM。', '- [31格更正建议](建议修订.csv)，含旧新值、理由、调查点、页码、切片、bbox、来源指纹。', '- [来源/状态审计](audit.json)。', '- 完整候选及剩余队列：`data/targeted_reviews/pattern-20261112-v2/queue.jsonl`、`remaining-queue.jsonl`。', '- 不可混同的执行证据：`data/targeted_reviews/pattern-20261112/batch001-agent-reviews.jsonl`、`batch002-agent-reviews.jsonl`；第一版两批实际选格和联系表保留，v2自动生成的batch001.json仅是新队列的建议首批，并非已执行批次。', '', f"修正后的11982格队列中，本次已对图的相交记录为{in_queue}格；扣除已检查项及新增人工确认后，待分批核查{len(remaining)}格。这些不是全部确定错误。", '', '## 解析修订与局限','', '首版音节正则漏包ŋ、ȵ等字符，可能把音节误切为后半段，故首版13269格队列已停用，原文件保留。v2补全Latin Extended和Greek字符范围；最终候选11982格。两批图像核查逐格有效，结论不以该误切推断为证据。', '', '筛选只涵盖已在Codex确定修订中重复出现的完整旧音节体（忽略调值）；不涵盖只改调值、整音节遗漏、未出现过的错误，以及所有其他声韵组合。第一批主要集中于高风险ɣu，第二批限制同模式数量以扩大覆盖；不是随机抽样，31/72不能外推全书错误率。后续按剩余队列分批对图，不把统计命中自动当成修订。', '', '完成本次72格不代表全书11982格已核完。后续人工继续修订时，应再次按指纹和最新有效confirm排除，不覆盖人工作业。']
(report/'README.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
(ROOT/'reports/pattern-review-20261112-v2/README.md').write_text('修正后的风险队列统计位于本目录；实际已执行72格核查及结论请见[总报告](../pattern-review-20261112/README.md)。\n',encoding='utf-8')
print(json.dumps(dict(checked=72,remaining=len(remaining),overlap=in_queue,stale=stale,reviews_unchanged=summary['reviews_unchanged_since_snapshot']),ensure_ascii=False))
