"""Independently check every handoff file hash and CSV/JSONL/review agreement."""
import argparse
import collections
import csv
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('folder',type=Path);ap.add_argument('--report',type=Path);args=ap.parse_args()
    folder=args.folder.absolute();assert not (folder/'整理中.txt').exists(), '交付目录尚未完成'
    checksum_path=folder/'附件/文件校验.json'
    items=json.loads(checksum_path.read_text(encoding='utf-8'))['files'];listed={i['path'] for i in items}
    def check(item):
        path=folder/item['path'];assert '..' not in Path(item['path']).parts and path.is_relative_to(folder)
        assert path.stat().st_size==int(item['bytes']), item['path']
        h=hashlib.sha256()
        with path.open('rb') as f:
            for chunk in iter(lambda:f.read(256*1024),b''):h.update(chunk)
        assert h.hexdigest()==item['sha256'],item['path']
        return 1
    with ThreadPoolExecutor(max_workers=12) as pool:verified=sum(pool.map(check,items))
    latest={};events_by_record={}
    for line in (folder/'附件/记录/人工修订历史.jsonl').open(encoding='utf-8'):
        if line.strip():
            e=json.loads(line);latest[e['record_id']]=e;events_by_record.setdefault(e['record_id'],[]).append(e)
    assert [p.name for p in folder.glob('*.csv')]==['词汇数据.csv']
    manual={}
    with (folder/'附件/来源/人工录入/词汇表.csv').open(encoding='utf-8-sig',newline='') as f:
        table=list(csv.reader(f))
        for row in table[1:]:
            for ci,value in enumerate(row[2:],1):manual[(row[0],f'{ci:02}')]=value
    csvrecords={};count=confirmed=doubt=0;max_cell_chars=0
    with (folder/'词汇数据.csv').open(encoding='utf-8-sig',newline='') as f:
        for row in csv.DictReader(f):
            max_cell_chars=max(max_cell_chars,max(len(v) for v in row.values()))
            rid=row['record_id'];assert rid not in csvrecords
            extra=json.loads(row['来源与附注']);rev=latest.get(rid)
            valid=rev if rev and rev['base_fingerprint']==row['来源指纹'] else None
            expected=valid['value'] if valid else row['后处理默认值']
            assert extra['current_review']==valid and row['当前读音']==expected,rid
            status=valid['action'] if valid else 'unreviewed'
            assert row['人工审核状态']==dict(confirm='人工确认',draft='草稿',unreviewed='未审核')[status],rid
            assert row['人工存疑']==str(int('/?' in expected)),rid
            assert row['图片链接'] in listed and row['原PDF'] in listed,rid
            if row['上下文图片链接']:assert row['上下文图片链接'] in listed,rid
            if row['人工录入来源']:
                assert row['人工录入来源'] in listed
                assert row['人工录入原值']==row['来源原值']==manual[(row['编号'],row['调查点编号'])],rid
            history=json.loads(row['修订历史'])
            assert history['human']==events_by_record.get(rid,[]),rid
            rebuilt=row['来源原值']
            for change in reversed(json.loads(row['后处理修订'])):
                i,j=change['span'];assert row['来源原值'][i:j]==change['old'];rebuilt=rebuilt[:i]+change['new']+rebuilt[j:]
            assert rebuilt==row['后处理默认值'],rid
            csvrecords[rid]=(row['OCR初读'],row['OCR复核候选'],json.loads(row['OCR分方法原串']),row['OCR校验者'],row['OCR校验日期'],row['OCR候选状态'])
            confirmed+=status=='confirm';doubt+=status=='confirm' and '/?' in expected;count+=1
    for line in (folder/'附件/来源/独立OCR.jsonl').open(encoding='utf-8'):
        r=json.loads(line);raw=r.get('ocr_raw_by_method',{'local_ocr':r.get('ocr_raw','')})
        state='未形成候选' if r['agent_candidate'] is None else '空串' if r['agent_candidate']=='' else '有候选'
        expected=(r.get('ocr_raw_by_method',{}).get('agent_visual_initial',r.get('ocr_raw','')) or '',r['agent_candidate'] or '',raw,r.get('reviewer') or '',r.get('review_date') or '',state)
        assert csvrecords[r['record_id']]==expected,r['record_id']
    stats=json.loads((folder/'附件/记录/数据清单.json').read_text(encoding='utf-8'))
    assert count==stats['records'] and confirmed==stats['human_confirmed'] and doubt==stats['human_confirmed_with_doubt']
    for path in folder.rglob('*.csv'):assert path.read_bytes().startswith(b'\xef\xbb\xbf'),path
    result=dict(folder=str(folder),verified_file_hashes=verified,records=count,human_confirmed=confirmed,
                human_confirmed_with_doubt=doubt,csv_ocr_manual_and_review_history_agree=True,postprocessing_replay_verified=True,all_csv_utf8_bom=True,
                primary_csv_fields=stats['primary_csv_fields'],files=len(items)+1,bytes=sum(int(i['bytes']) for i in items)+checksum_path.stat().st_size,
                max_csv_cell_characters=max_cell_chars,within_excel_cell_text_limit=max_cell_chars<=32767,
                no_archive_created=not any(folder.rglob('*.zip')))
    if args.report:
        args.report.parent.mkdir(parents=True,exist_ok=True);args.report.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
