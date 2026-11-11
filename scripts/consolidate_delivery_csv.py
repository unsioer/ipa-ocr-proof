"""Reduce a generated delivery to one primary CSV plus images and source attachments."""
import argparse
import csv
import hashlib
import itertools
import json
from pathlib import Path

ROOT=Path(__file__).absolute().parents[1]
COLUMNS=['record_id','编号','词目','调查点编号','调查点名称','PDF页','印刷页','记录类型','来源行',
         '人工录入原值','人工录入来源','OCR初读','OCR分方法原串','OCR复核候选','OCR候选状态','OCR校验者','OCR校验日期',
         '来源原值','后处理默认值','后处理规则','后处理修订','当前读音','当前值来源','人工审核状态','人工存疑',
         '校对者','审核时间','备注','文字状态','附标状态','调值状态','布局状态','原书空白状态','来源冲突',
         '图片链接','上下文图片链接','原PDF','原页图像尺寸','原页像素框','原页多边形','PDF点坐标框',
         '来源指纹','人工修订号','告警','来源与附注','修订历史']


def compact(value):return json.dumps(value,ensure_ascii=False,separators=(',',':'))
def candidate_state(value):return '未形成候选' if value is None else '空串' if value=='' else '有候选'
def file_info(path,root):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(256*1024),b''):h.update(chunk)
    return dict(path=path.relative_to(root).as_posix(),bytes=path.stat().st_size,sha256=h.hexdigest())


def relocate_sources(value):
    if isinstance(value,list):return [relocate_sources(v) for v in value]
    if isinstance(value,dict):
        return {k:('附件/'+v if k in ('path','snapshot','source_pdf') and isinstance(v,str) and v.startswith('来源/') else relocate_sources(v)) for k,v in value.items()}
    return value


def consolidate(folder):
    folder=Path(folder).absolute()
    assert '..' not in folder.parts and folder.is_relative_to(ROOT/'deliverables')
    assert not (folder/'整理中.txt').exists(), '须等待基础目录整理完成'
    assert not (folder/'词汇数据.csv').exists() and not (folder/'附件').exists()
    with (folder/'记录/文件校验.csv').open(encoding='utf-8-sig',newline='') as f:checks=list(csv.DictReader(f))
    stats=json.loads((folder/'记录/数据清单.json').read_text(encoding='utf-8'))
    ocr={}
    for line in (folder/'来源/独立OCR.jsonl').open(encoding='utf-8'):
        r=json.loads(line)
        ocr[r['record_id']]=dict(raw=r.get('ocr_raw_by_method',{'local_ocr':r.get('ocr_raw','')}),
                                 reviewer=r.get('reviewer',''),date=r.get('review_date',''),candidate_state=candidate_state(r['agent_candidate']))
    human={}
    for line in (folder/'记录/人工修订历史.jsonl').open(encoding='utf-8'):
        if line.strip():
            event=json.loads(line);human.setdefault(event['record_id'],[]).append(event)
    (folder/'整理中.txt').write_text('正在合并主表，请勿交付。\n',encoding='utf-8')
    target=folder/'词汇数据.csv';pending=folder/'词汇数据.csv.tmp';count=confirmed=0
    represented=set('record_id book_entry_id headword_raw dialect_id dialect_name pdf_page printed_page source_row_number record_type base_value postprocessed_value current_value human_review_status manual_uncertainty text_status diacritic_status tone_status layout_status blank_status source_conflict crop_path context_crop_path source_pdf image_size bbox_image polygon_image bbox_pdf base_fingerprint historical_revisions historical_layout_revisions postprocessing issues'.split())
    with (folder/'数据/当前结果.csv').open(encoding='utf-8-sig',newline='') as cf,(folder/'数据/完整记录.jsonl').open(encoding='utf-8') as jf,pending.open('w',encoding='utf-8-sig',newline='') as out:
        writer=csv.DictWriter(out,fieldnames=COLUMNS);writer.writeheader()
        for row,line in itertools.zip_longest(csv.DictReader(cf),jf):
            assert row is not None and line is not None
            r=json.loads(line);rid=r['record_id'];assert rid==row['record_id']
            row['图片链接']=row.pop('切片路径');row['上下文图片链接']=row.pop('上下文切片路径')
            row['原PDF']='附件/'+row['原PDF']
            manual=r['base_provenance']=='human_entered_unverified'
            row['人工录入原值']=r['base_value'] if manual else ''
            row['人工录入来源']='附件/来源/人工录入/词汇表.csv' if manual else ''
            row['OCR分方法原串']=compact(ocr[rid]['raw']);row['OCR校验者']=ocr[rid]['reviewer'];row['OCR校验日期']=ocr[rid]['date']
            row['OCR候选状态']=ocr[rid]['candidate_state']
            changes=r.get('postprocessing',{}).get('changes',[])
            row['后处理规则']=compact(sorted({c['rule_id'] for c in changes}));row['后处理修订']=compact(changes)
            row['来源与附注']=compact(relocate_sources({k:v for k,v in r.items() if k not in represented}))
            row['修订历史']=compact(dict(human=human.get(rid,[]),ocr=r.get('historical_revisions',[]),layout=r.get('historical_layout_revisions',[])))
            assert set(row)==set(COLUMNS),(set(row)-set(COLUMNS),set(COLUMNS)-set(row))
            writer.writerow(row);count+=1;confirmed+=row['人工审核状态']=='人工确认'
    assert count==stats['records'] and confirmed==stats['human_confirmed']
    pending.rename(target)
    attachments=folder/'附件';attachments.mkdir()
    # Both sides are fixed, checked children of this generated delivery directory.
    for name in ('来源','记录'):
        source=folder/name;destination=attachments/name
        assert source.is_relative_to(folder) and destination.is_relative_to(folder)
        source.rename(destination)
    for name in ('当前结果.csv','人工审核结果.csv','完整记录.jsonl'):(folder/'数据'/name).unlink()
    (folder/'数据').rmdir()
    (attachments/'记录/文件校验.csv').unlink()
    stats.update(primary_csv='词汇数据.csv',primary_csv_fields=len(COLUMNS),primary_csv_rows=count,
                 layout='one primary CSV + 图片 + 附件; no archive',csv_json_columns=['OCR分方法原串','后处理规则','后处理修订','告警','来源与附注','修订历史'])
    stats['ocr_candidate_states']={state:sum(v['candidate_state']==state for v in ocr.values()) for state in ('未形成候选','空串','有候选')}
    statspath=attachments/'记录/数据清单.json';statspath.write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    readme=f'''# 交付说明

快照：{stats['snapshot_at']}。主表共{count:,}格、{stats['table_pages']}个词表页；人工确认{stats['human_confirmed']:,}格，其中存疑{stats['human_confirmed_with_doubt']}格。其他记录未完成人工审核。

- **直接处理 `词汇数据.csv`**：每格一行，{len(COLUMNS)}列。已合并人工原录、分方法OCR原串/复核候选、后处理值、当前采用值及审核信息；无需再拼接其他表。全部格子均保留，含空白格。UTF-8 BOM；编号和record_id应按文本读取。
- **`图片/`**：按PDF物理页分文件夹，主表“图片链接”是相对本目录的路径；长串另有上下文图。没有复制重复整页PNG和检查拼图。
- **`附件/`**：仅供追溯，保存原PDF/Excel、人工原录CSV、独立OCR、完整审核历史、后处理依据、页序与质量等；日常使用主表即可。

当前读音优先级：有效人工审核/草稿 → 后处理默认值 → 来源原值。人工录入原值不等于已审核；“来源原值”在前24词来自人工表，其他主要来自OCR。`/?`是人工存疑，审核过仍算人工确认。agent的文字/附标verified不代表人工确认。

唯一关联键为`record_id`；编号是印刷页码-页内词目次序，PDF页从1起算。像素bbox格式[left,top,right,bottom)，多边形及“原页图像尺寸”对应原页；PDF点坐标框用于回查附件原PDF。无调查点的说明栏不能按来源行号套语言点。

较复杂的原串、后处理变更、疑点、来源附注和修订历史以JSON放在单元格内，可用json.loads读取；没有去掉附标或原始差异。`附件/文件校验.json`记录各文件大小及SHA-256，不含其自身。正文2–808词表已覆盖，377为分隔页；附录未转写。本目录未生成压缩包。

“OCR候选状态”区分未形成候选、空串和有候选；空串本身不代表原书空白，应结合空白状态及图片判断。
'''
    (folder/'交付说明.md').write_text(readme,encoding='utf-8')
    changed={'交付说明.md','附件/记录/数据清单.json'};final=[]
    for item in checks:
        old=item['path']
        if old.startswith('数据/') or old in ('记录/文件校验.csv',):continue
        new='附件/'+old if old.startswith(('来源/','记录/')) else old
        if new in changed:continue
        final.append(dict(path=new,bytes=int(item['bytes']),sha256=item['sha256']))
    for path in (target,folder/'交付说明.md',statspath):final.append(file_info(path,folder))
    (attachments/'文件校验.json').write_text(json.dumps(dict(files=sorted(final,key=lambda i:i['path'])),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (folder/'整理中.txt').unlink()
    return dict(output=str(folder),primary_csv=str(target),records=count,fields=len(COLUMNS),human_confirmed=confirmed)


def upgrade_candidate_state(folder):
    folder=Path(folder).absolute();assert folder.is_relative_to(ROOT/'deliverables') and '..' not in folder.parts
    assert not (folder/'整理中.txt').exists()
    states={}
    for line in (folder/'附件/来源/独立OCR.jsonl').open(encoding='utf-8'):
        r=json.loads(line);states[r['record_id']]=candidate_state(r['agent_candidate'])
    (folder/'整理中.txt').write_text('正在明确OCR缺失值口径。\n',encoding='utf-8')
    target=folder/'词汇数据.csv';pending=folder/'词汇数据.csv.tmp';counts={};n=0
    with target.open(encoding='utf-8-sig',newline='') as source,pending.open('w',encoding='utf-8-sig',newline='') as dest:
        writer=csv.DictWriter(dest,fieldnames=COLUMNS);writer.writeheader()
        for row in csv.DictReader(source):
            row['OCR候选状态']=states[row['record_id']];counts[row['OCR候选状态']]=counts.get(row['OCR候选状态'],0)+1
            writer.writerow(row);n+=1
    assert n==len(states)
    pending.replace(target)
    statspath=folder/'附件/记录/数据清单.json';stats=json.loads(statspath.read_text(encoding='utf-8'))
    previous_fields=stats['primary_csv_fields'];stats['primary_csv_fields']=len(COLUMNS);stats['ocr_candidate_states']=counts
    statspath.write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    readme=folder/'交付说明.md';text=readme.read_text(encoding='utf-8').replace(f'{previous_fields}列',f'{len(COLUMNS)}列')
    text+='\n“OCR候选状态”区分未形成候选、空串和有候选；空串本身不代表原书空白，应结合空白状态及图片判断。\n'
    readme.write_text(text,encoding='utf-8')
    checksum=folder/'附件/文件校验.json';manifest=json.loads(checksum.read_text(encoding='utf-8'))
    changed={p.relative_to(folder).as_posix():p for p in (target,readme,statspath)}
    manifest['files']=[file_info(changed[item['path']],folder) if item['path'] in changed else item for item in manifest['files']]
    checksum.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (folder/'整理中.txt').unlink()
    return dict(records=n,fields=len(COLUMNS),ocr_candidate_states=counts)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('folder',type=Path);ap.add_argument('--upgrade-candidate-state',action='store_true');args=ap.parse_args()
    print(json.dumps(upgrade_candidate_state(args.folder) if args.upgrade_candidate_state else consolidate(args.folder),ensure_ascii=False))
