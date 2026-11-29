"""Build a self-contained handoff folder, without zipping or changing sources."""
import argparse
import collections
import csv
import hashlib
import io
import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from export_shared_confirmations import shared_confirmation_lines
from proof_accounts import Database, add_database_argument, is_mysql_database

ROOT = Path(__file__).absolute().parents[1]
FIELDS = ['record_id','编号','词目','调查点编号','调查点名称','PDF页','印刷页','记录类型','来源行',
          '当前读音','当前值来源','人工审核状态','人工存疑','来源原值','后处理默认值','OCR初读','OCR复核候选',
          '校对者','审核时间','备注','文字状态','附标状态','调值状态','布局状态','原书空白状态','来源冲突',
          '切片路径','上下文切片路径','原PDF','原页图像尺寸','原页像素框','原页多边形','PDF点坐标框',
          '来源指纹','人工修订号','告警']


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def lines(raw):
    return [json.loads(line) for line in raw.decode('utf-8-sig').splitlines() if line.strip()]


def merge_record(record, latest):
    review=latest.get(record['record_id'])
    conflict=bool(review and review['base_fingerprint']!=record['base_fingerprint'])
    current=None if conflict else review
    value=current['value'] if current else record.get('postprocessed_value',record['base_value'])
    result=dict(record,current_value=value,current_review=current,stale_review=review if conflict else None,
                source_conflict=conflict,manual_uncertainty='/?' in value,
                human_review_status=current['action'] if current else 'unreviewed')
    return result


def csv_row(r, ocr):
    review=r['current_review'] or {}
    initial,candidate=ocr[r['record_id']]
    origin='人工确认' if review.get('action')=='confirm' else '人工草稿' if review else '人工旧录入（未审）' if r['base_provenance']=='human_entered_unverified' else 'OCR候选（未人工审）'
    return [r['record_id'],r['book_entry_id'],r['headword_raw'],r.get('dialect_id'),r.get('dialect_name'),
            r['pdf_page'],r.get('printed_page'),r.get('record_type','dialect_reading'),r.get('source_row_number'),
            r['current_value'],origin,dict(confirm='人工确认',draft='草稿',unreviewed='未审核')[r['human_review_status']],
            int(r['manual_uncertainty']),r['base_value'],r.get('postprocessed_value',r['base_value']),initial,candidate,
            review.get('reviewer',''),review.get('timestamp',''),review.get('note',''),
            *[review.get(k,r.get(k,'unreviewed')) for k in ('text_status','diacritic_status','tone_status')],
            r.get('layout_status'),r.get('blank_status'),int(r['source_conflict']),r['crop_path'],r.get('context_crop_path',''),
            r['source_pdf'],*[json.dumps(r.get(k),ensure_ascii=False,separators=(',',':')) for k in ('image_size','bbox_image','polygon_image','bbox_pdf')],
            r['base_fingerprint'],review.get('revision',''),json.dumps(r.get('issues',[])+r.get('postprocessing',{}).get('warnings',[]),ensure_ascii=False,separators=(',',':'))]


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--output',type=Path)
    add_database_argument(ap,required=False);args=ap.parse_args()
    database=Database(args.database) if args.database else None
    now=datetime.now(timezone(timedelta(hours=8)))
    out=(args.output or ROOT/'deliverables'/f'YiCorpus_交付_{now:%Y%m%d_%H%M%S}').absolute()
    assert out.is_relative_to(ROOT/'deliverables'), '交付目录须位于本工程deliverables内'
    out.mkdir(parents=True,exist_ok=False)
    (out/'整理中.txt').write_text('整理未完成，请勿交付。\n',encoding='utf-8')
    for name in ('数据','来源/人工录入','记录/后处理','图片'): (out/name).mkdir(parents=True,exist_ok=True)
    checks=[]
    def write(relative, raw):
        path=out/relative;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(raw)
        checks.append(dict(path=path.relative_to(out).as_posix(),bytes=len(raw),sha256=digest(raw)))
        return checks[-1]['sha256']
    def copy(source, relative):
        source=Path(source).absolute();assert '..' not in source.parts and source.is_relative_to(ROOT)
        raw=source.read_bytes();return write(relative,raw)
    corpus_path=ROOT/'data/proof/corpus.jsonl';corpus_raw=corpus_path.read_bytes();records=lines(corpus_raw)
    manifest_raw=(ROOT/'data/proof/manifest.json').read_bytes();manifest=json.loads(manifest_raw)
    assert len(records)==manifest['records']==len({r['record_id'] for r in records})
    working=ROOT/manifest['manual_working_csv'];working_raw=working.read_bytes()
    assert digest(working_raw)==manifest['manual_sha256'], '人工CSV已变，须先完整导入最新来源再整理'
    snapshot=json.loads((ROOT/'data/ocr/snapshots/current.json').read_text(encoding='utf-8'))
    snapdir=ROOT/'data/ocr/snapshots'/snapshot['snapshot_id'];snapmanifest=json.loads((snapdir/'manifest.json').read_text(encoding='utf-8'))
    ocr={}
    with (snapdir/'ocr.jsonl').open(encoding='utf-8') as f:
        for line in f:
            r=json.loads(line);assert r['record_id'] not in ocr
            ocr[r['record_id']]=(r.get('ocr_raw_by_method',{}).get('agent_visual_initial',r.get('ocr_raw','')),r['agent_candidate'])
    assert set(ocr)=={r['record_id'] for r in records}, 'OCR快照与当前格子范围不一致'
    assert copy(snapdir/'ocr.jsonl','来源/独立OCR.jsonl')==snapmanifest['files']['ocr.jsonl']
    copy(snapdir/'manifest.json','来源/OCR快照清单.json')
    source_manifest=json.loads((ROOT/'data/source_manifest.json').read_text(encoding='utf-8'))
    for entry in source_manifest['sources']:
        target='来源/原始扫描.pdf' if entry['file'].lower().endswith('.pdf') else '来源/原始录入.xlsx'
        assert copy(ROOT/entry['file'],target)==entry['sha256'], f"原件哈希变化：{entry['file']}"
    copy(ROOT/'data/source_manifest.json','来源/原件清单.json')
    for name in ('词汇表.csv','音系.csv','词表说明.csv'):copy(ROOT/'data/excel_csv'/name,f'来源/人工录入/{name}')
    copy(ROOT/'data/pages.csv','记录/页序与质量.csv');copy(ROOT/'data/ocr_page_plan.csv','记录/OCR执行范围.csv')
    pipeline=manifest['postprocessing']['rule_id'];postdir=ROOT/'data/postprocessing'/pipeline
    for path in sorted(postdir.iterdir()):
        if path.is_file():copy(path,'记录/后处理/'+path.name)
    for folder in ('ipa_postprocessing_v4','ipa_postprocessing_v6'):
        path=ROOT/'data/postprocessing'/folder/'reference-check.json'
        if path.exists():copy(path,f'记录/后处理/参考核查-{folder}.json')
    for path in ('scripts/postprocess_ipa.py','scripts/parse_phonology.py','data/phonology_rules.json'):
        copy(ROOT/path,'记录/后处理/规则源码/'+Path(path).name)
    print(f'开始复制 {len(records):,} 张切片',flush=True)
    context_count=0
    for i,r in enumerate(records,1):
        rid=r['record_id'];assert re.fullmatch(r'[A-Za-z0-9_.-]+',rid)
        old=r['crop_path'];new=f"图片/p{r['pdf_page']:04}/{rid}.png";raw=(ROOT/old).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n'),old
        write(new,raw)
        r['workspace_paths']={k:r[k] for k in ('crop_path','page_image','context_crop_path') if k in r}
        r['crop_path']=new;r.pop('page_image',None);r['source_pdf']='来源/原始扫描.pdf'
        if r.get('context_crop_path'):
            newcontext=f'图片/上下文/{rid}.png';copy(ROOT/r['context_crop_path'],newcontext);r['context_crop_path']=newcontext;context_count+=1
        for source in r.get('sources',[]):
            if source.get('path','').startswith('data/excel_csv/'):
                source['workspace_path']=source['path'];source['path']='来源/人工录入/'+Path(source['path']).name
            if source.get('snapshot_sha256')==manifest['manual_sha256']:
                source['workspace_snapshot']=source.get('snapshot');source['snapshot']='来源/人工录入/词汇表.csv'
        if i%10000==0:print(f'切片 {i:,}/{len(records):,}',flush=True)
    # Capture complete review lines after copying images so the handoff is current.
    if database:
        with database.connect(read_only=True) as connection:
            review_raw=''.join(shared_confirmation_lines(connection)).encode('utf-8')
    else:
        reviews_path=ROOT/'data/proof/reviews.jsonl';review_raw=reviews_path.read_bytes() if reviews_path.exists() else b''
        if review_raw and not review_raw.endswith(b'\n'):review_raw=review_raw[:review_raw.rfind(b'\n')+1]
    events=lines(review_raw);latest={e['record_id']:e for e in events};snapshot_at=datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds')
    assert corpus_path.read_bytes()==corpus_raw and (ROOT/'data/proof/manifest.json').read_bytes()==manifest_raw,'语料整理期间改变，请重建交付'
    assert working.read_bytes()==working_raw,'人工CSV整理期间改变，请重新导入'
    write('记录/人工修订历史.jsonl',review_raw)
    merged=[merge_record(r,latest) for r in records]
    unknown=set(latest)-{r['record_id'] for r in records}
    assert not unknown, f'人工修订含未接入来源：{sorted(unknown)}'
    counts=collections.Counter(r['human_review_status'] for r in merged)
    stats=dict(snapshot_at=snapshot_at,records=len(merged),table_pages=len({r['pdf_page'] for r in merged}),
               words=len({r['book_entry_id'] for r in merged}),manual_entered_cells=manifest['manual_cells'],ocr_based_cells=manifest['ocr_cells'],
               human_confirmed=counts['confirm'],human_drafts=counts['draft'],not_human_reviewed=counts['unreviewed'],
               human_confirmed_with_doubt=sum(r['human_review_status']=='confirm' and r['manual_uncertainty'] for r in merged),
               current_blank_cells=sum(not r['current_value'].strip() for r in merged),source_conflicts=sum(r['source_conflict'] for r in merged),
               human_revision_events=len(events),cell_images=len(records),context_images=context_count,postprocessing_version=pipeline,
               postprocessing_warnings=manifest['postprocessing'].get('warnings',0))
    outputs={name:(out/name).open('w',encoding='utf-8-sig',newline='') for name in ('数据/当前结果.csv','数据/人工审核结果.csv')}
    writers={name:csv.writer(handle) for name,handle in outputs.items()}
    for writer in writers.values():writer.writerow(FIELDS)
    jsonpath=out/'数据/完整记录.jsonl'
    with jsonpath.open('w',encoding='utf-8',newline='\n') as f:
        for r in merged:
            row=csv_row(r,ocr);writers['数据/当前结果.csv'].writerow(row)
            if r['current_review'] or r['source_conflict']:writers['数据/人工审核结果.csv'].writerow(row)
            f.write(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n')
    for handle in outputs.values():handle.close()
    for path in [*outputs,jsonpath.relative_to(out).as_posix()]:
        raw=(out/path).read_bytes();checks.append(dict(path=path,bytes=len(raw),sha256=digest(raw)))
    for key,name in [('historical_revisions','OCR修订历史'),('historical_layout_revisions','定位修订历史')]:
        data=''.join(json.dumps(dict(record_id=r['record_id'],pdf_page=r['pdf_page'],event=e),ensure_ascii=False)+'\n' for r in merged for e in r.get(key,[]))
        write(f'记录/{name}.jsonl',data.encode('utf-8'))
    stats['review_source']=('mysql-shared-confirmations' if is_mysql_database(args.database) else 'sqlite-shared-confirmations') if database else 'legacy-jsonl'
    stats['input_sha256']=dict(corpus=digest(corpus_raw),manual_csv=digest(working_raw),human_reviews=digest(review_raw),ocr=snapmanifest['files']['ocr.jsonl'])
    write('记录/数据清单.json',(json.dumps(stats,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
    readme=f'''# 云南彝语方言词语汇编：交付说明

快照时间：{snapshot_at}。共{stats['table_pages']}个词表页、{stats['records']:,}格；人工确认{stats['human_confirmed']:,}格（其中存疑{stats['human_confirmed_with_doubt']}格），人工草稿{stats['human_drafts']}格。其余尚未人工审核，不能当成校验版。正文覆盖2–808页，377为分隔页；附录未转写。

1. **先看 `数据/当前结果.csv`**：一格一行，包含空白格。当前读音优先取有效人工修订，其次后处理值，再其次来源原值。`人工审核结果.csv`只列已有网页审核/草稿或来源冲突的格子。CSV均为UTF-8 BOM，可用Excel打开。
2. **图片**：`图片/pNNNN/record_id.png`，NNNN为PDF物理页。用主表的“切片路径”关联；少数长串另有上下文切片。原页直接看`来源/原始扫描.pdf`，位置和坐标在完整记录中；不重复附带整页PNG或检查拼图。
3. **来源**：人工录入CSV、原始Excel、独立OCR分别保存，未相互覆盖。独立OCR保留初读/复核候选与agent状态，不代表人工确认。主表“来源原值”是本格导入基值，前24词来自人工表。
4. **记录**：人工修订历史逐条保留；另有OCR/定位修订、当前后处理变更及{stats['postprocessing_warnings']}处待判定告警、页序和执行范围。`完整记录.jsonl`包含全部来源、疑点、当前修订与坐标，适合程序读取。音系CSV仅作参考，不代表已逐格对图审定。

`record_id`是唯一关联键；“编号”为印刷页码-页内词目次序。PDF页从1起算，与印刷页不同。说明栏可能无调查点，不能按行号套语言点。`/?`表示人工存疑，审核过仍计为人工确认；文字/附标状态的verified也可能来自agent，判断人工审核应看“人工审核状态”。

像素框为左上原点的[left,top,right,bottom)，多边形和像素尺寸保留原页坐标；`bbox_pdf`单位为PDF点。历史中的原工程路径仅供追溯，随包可直接使用`crop_path`、`context_crop_path`及`source_pdf`。后续修改请按record_id另存新值、理由和校对者，不覆盖来源层。

`记录/文件校验.csv`列出文件大小及SHA-256（不含其自身）。本目录不含压缩包；时间点之后新增的审核不在此快照内。
'''
    write('交付说明.md',readme.encode('utf-8'))
    checksum_path=out/'记录/文件校验.csv'
    with checksum_path.open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=['path','bytes','sha256']);writer.writeheader();writer.writerows(sorted(checks,key=lambda c:c['path']))
    # Verify final CSV semantics and all primary image links at the actual output boundary.
    checked=confirmed=doubt=0
    with (out/'数据/当前结果.csv').open(encoding='utf-8-sig',newline='') as f:
        for row in csv.DictReader(f):
            checked+=1;confirmed+=row['人工审核状态']=='人工确认';doubt+=row['人工存疑']=='1'
            assert (out/row['切片路径']).is_file(),row['record_id']
            assert row['人工存疑']==str(int('/?' in row['当前读音'])),row['record_id']
    assert checked==len(records) and confirmed==stats['human_confirmed']
    stats['verified_output_rows']=checked;stats['files']=len(checks)+1;stats['bytes']=sum(c['bytes'] for c in checks)+checksum_path.stat().st_size
    (out/'整理中.txt').unlink()
    from consolidate_delivery_csv import consolidate
    print(json.dumps(consolidate(out),ensure_ascii=False),flush=True)


if __name__=='__main__':main()
