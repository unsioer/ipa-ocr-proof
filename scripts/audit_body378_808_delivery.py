# -*- coding: utf-8 -*-
"""Read-only delivery audit; writes only the independent run's audit report."""
import collections, csv, hashlib, json
from pathlib import Path

ROOT=Path(__file__).absolute().parents[1]
RUN=ROOT/'data/ocr/runs/body378-808'

def read_jl(path):
    return [json.loads(x) for x in path.read_text(encoding='utf-8-sig').splitlines() if x.strip()]

def main():
    progress=json.loads((RUN/'progress.json').read_text(encoding='utf-8'))
    rows=read_jl(RUN/'cells.jsonl'); errors=[]
    sources={
        '云南彝语方言词语汇编.pdf':'be62339cc9c009bff654dda74da5ea98ef4128ca84938cad044c708610d11915',
        '云南彝语方言词语汇编 -赵小保 20261023.xlsx':'c855ee5c2ddf706b3ad2363c62c2cddfa2e9420b2ad2c1b5a533736ace71ee6d',
        'data/excel_csv/词汇表.csv':'318ee213a95618eba64fb202beebdcfca2648cd3fa1d995c91b6562c515ee8f4',
    }
    hashes={}
    for name,expected in sources.items():
        p=ROOT/name
        if not p.exists(): errors.append('Missing immutable source: '+name);continue
        actual=hashlib.sha256(p.read_bytes()).hexdigest();hashes[name]=actual
        if actual!=expected: errors.append('Source changed since run baseline: '+name)
    actual_pages=sorted({r['pdf_page'] for r in rows})
    expected_pages=list(range(401,832))
    if actual_pages!=expected_pages: errors.append('Incomplete page coverage')
    if len(rows)!=progress['cells']: errors.append('Aggregate cell count mismatch')
    if len({r['record_id'] for r in rows})!=len(rows): errors.append('Duplicate record IDs')
    warnings=collections.Counter();warning_rows=0;bom_count=0;canonical={};layout_revision_count=0
    for page in actual_pages:
        f=ROOT/f'data/ocr/pages/p{page:04}'
        for name in ['cells_initial.jsonl','cells.jsonl','reviews.jsonl','revisions.jsonl','warnings.jsonl','headwords.csv','manifest.json']:
            if not (f/name).is_file(): errors.append(f'p{page:04}: missing {name}')
        if (f/'headwords.csv').read_bytes().startswith(b'\xef\xbb\xbf'): bom_count+=1
        else: errors.append(f'p{page:04}: headwords.csv lacks UTF-8 BOM')
        for w in read_jl(f/'warnings.jsonl'):
            warning_rows+=1;warnings[str(w.get('code',w.get('warning_code','unspecified')))]+=1
        canonical.update((r['record_id'],r) for r in read_jl(f/'cells.jsonl'))
        if (f/'layout_revisions.jsonl').exists(): layout_revision_count+=len(read_jl(f/'layout_revisions.jsonl'))
    for name in ['candidates.csv','source-statements.csv']:
        if not (RUN/name).read_bytes().startswith(b'\xef\xbb\xbf'): errors.append(name+' lacks BOM')
    queue=json.loads((RUN/'queue.json').read_text(encoding='utf-8'));batch_csv_count=0
    for chunk in queue['chunks']:
        batch=chunk['batch']
        if not (ROOT/f'reports/ocr/{batch}.md').is_file(): errors.append('Missing batch report: '+batch)
        if not list((ROOT/'data/ocr').glob(batch+'*.tsv')): errors.append('Missing initial TSV: '+batch)
        csvs=list((ROOT/'data/ocr/exports').glob('batch-'+batch+'*.csv'))
        if not csvs: errors.append('Missing batch CSV: '+batch)
        for p in csvs:
            batch_csv_count+=1
            with p.open('rb') as f: prefix=f.read(3)
            if prefix!=b'\xef\xbb\xbf': errors.append('Batch CSV lacks BOM: '+p.name)
            if p.name.endswith('-status.csv'):
                with p.open(encoding='utf-8-sig',newline='') as stream: status_rows=list(csv.DictReader(stream))
                wanted={rid for rid,r in canonical.items() if chunk['pdf_first']<=r['pdf_page']<=chunk['pdf_last']}
                if {r['record_id'] for r in status_rows}!=wanted or len(status_rows)!=len(wanted):
                    errors.append('Status CSV coverage mismatch: '+p.name)
                for row in status_rows:
                    source=canonical.get(row['record_id'],{})
                    for key in ['agent_candidate','headword_raw','layout_status','text_status','diacritic_status','tone_status','blank_status','status']:
                        if row.get(key,'')!=str(source.get(key) or ''):
                            errors.append('Stale status CSV: '+p.name+' '+row['record_id']+' '+key)
    overrides=read_jl(RUN/'metadata-status-overrides.jsonl');by_id={r['record_id']:r for r in rows}
    for o in overrides:
        r=by_id[o['record_id']]
        if r['diacritic_status']!='needs_review': errors.append('Missing derived review status: '+o['record_id'])
        if hashlib.sha256(r['agent_candidate'].encode('utf-8')).hexdigest()!=o['candidate_sha256']: errors.append('Override candidate hash mismatch: '+o['record_id'])
    result=dict(complete=not errors,errors=errors,validated_pages=len(actual_pages),expected_pages=431,cells=len(rows),
                immutable_source_sha256=hashes,headwords_csv_bom_pages=bom_count,batch_csv_bom_files=batch_csv_count,warning_rows=warning_rows,
                warning_codes=dict(warnings),metadata_status_overrides=len(overrides),layout_coordinate_revisions=layout_revision_count,layout_needs_review_cells=progress.get('layout_needs_review_cells',0),human_verified=0,
                note='结构/来源/编码检查；不代表人工审定、全IPA字形确定或新增目视校验。')
    (RUN/'delivery-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    status='完成初轮OCR及代理二读，结构检查通过' if not errors else '尚有交付检查问题，不能声明完成'
    text=f'''# 正文378–808页OCR交付

{status}。正文378–808对应PDF401–831，目标431页；本报告据已落盘数据生成，不将程序检查写成新增目视核验。

|项目|数量|
|---|---:|
|已交付页|{len(actual_pages)} / 431|
|来源网格|{len(rows)}|
|普通调查点词目列|{progress.get('lexical_entries',0)}|
|独立说明栏|{progress.get('source_statement_columns',0)}|
|说明栏来源格（含原书空白）|{progress.get('source_statement_cells',0)}|
|目视确认源空白|{progress['source_blank']}|
|仍有开放问题的格|{progress['unresolved_cells']}|
|附标待核格|{progress['diacritic_needs_review']}|
|逐格二读修订记录|{progress['revisions']}|
|定位坐标修订记录（不改IPA）|{layout_revision_count}|
|扫描裁边等导致布局待核格|{progress.get('layout_needs_review_cells',0)}|
|程序附标状态提示|{len(overrides)}|
|人工审定格|0|

各批代理实际查看原页、格线覆盖图和全部七行放大片，初稿保存后再次逐片二读；具体范围与证据在逐格review_scope、reviews.jsonl及reports/ocr/D*.md。数字字母、细下横/下圈/鼻化等附标、旧式字形、无调串、小字、多读、原印异常分别保留疑点。开放问题也包括音系参考表warning，不能将其数量理解为已确认OCR错误。此版仍需人工校对，未作准确率承诺。

正文801/PDF824及807/PDF830的右外框在扫描域外，右列共56格保留layout/status needs_review，只定位可见扫描域，未伪造原边界；页身份、28行及词列归属仍可追溯。正文741/PDF764三格的可见域定位另有3条坐标修订及改前快照，原逻辑四角保留，IPA与原裁片不改。来源/结构完整性检查通过不表示这些边界或全部IPA已确定。

## 可用文件

- [候选宽表（UTF-8 BOM）](candidates.csv)：普通调查点读音；编号为三位原书页码-词列次序。
- [逐格候选与来源](cells.jsonl)：原始候选、二读值、状态、问题、切片和原图坐标。
- [独立说明表（UTF-8 BOM）](source-statements.csv)：独立说明格（如有），保留来源行、汉字标签及IPA，调查点关联未断言。
- [逐批进度](PROGRESS.md)、[检查结果](delivery-audit.json)、[附标状态提示](metadata-status-overrides.jsonl)、[协调抽查记录](COORDINATOR-NOTES.md)。
- [状态CSV同步检查](status-export-sync.json)：按逐页canonical检查全部批次状态CSV；只同步可再生导出，不改来源格或人工数据。
- [统一校对台](http://127.0.0.1:8765/proof/)：本轮新页已接入；来源指纹和网页实查记录见[接入检查](proof-integration-check.json)。

原始视觉TSV、二读决策、旧新值修订和warning按批次保存在data/ocr/，逐页在data/ocr/pages/pNNNN，图片/多边形/bbox/切片在derived/ocr/pNNNN。单独词头更正见各批报告与其独立记录，不混入上述逐格串修订数量；程序状态提示也不改原IPA。逐页源文件保持独立，汇总覆盖提示保留source_review_status。

## 来源与边界

PDF、XLSX和人工词汇CSV与运行基线SHA-256比对结果见delivery-audit.json。未写入这些原件，也未改正文13/PDF36的GLM产物。全书计划由主代理按实际产物同步；当前交付为独立候选数据，不直接覆盖人工录入结果。任务止于正文808，未扩到附录。

结构验收检查全范围覆盖、唯一ID、页/词位置、逐页摘要、bbox/多边形/切片、原始初稿与reviews的存在及BOM编码；已通过页使用四份源文件组合哈希缓存，详见README。结构检查不能证明每个IPA字符正确。
'''
    if errors: text+='\n未解决检查问题：\n'+''.join('- '+e+'\n' for e in errors)
    (RUN/'DELIVERY.md').write_text(text,encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__': main()
