"""Export latest valid, nonblank human confirmations with independent OCR and crops.

Run from any directory: python -X utf8 scripts/export_confirmed.py
Each invocation creates a new snapshot; previous exports and source data stay intact.
"""
import argparse
import csv
import hashlib
import json
import shutil
from datetime import datetime, timezone, timedelta
from pathlib import Path

from postprocess_ipa import ROOT, PIPELINE, postprocess
from proof_accounts import Database, is_mysql_database


FIELDS = ['record_id','编号','词目','调查点编号','调查点名称','PDF页','印刷页',
          'ChatGPT识别结果_后处理前','后处理后结果','人工识别结果','识别者','识别候选状态',
          '后处理版本','后处理变更','后处理告警','人工存疑','校对者','审核时间','审核备注',
          '人工修订号','来源指纹','图片链接','原页像素框','原页多边形']


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(',', ':'))


def export(root=ROOT, output=None, database_path=None):
    root=Path(root).absolute()
    corpus_path=root/'data/proof/corpus.jsonl'
    if database_path is None:
        review_raw=(root/'data/proof/reviews.jsonl').read_bytes()
        latest={}
        for line in review_raw.decode('utf-8').splitlines():
            if line.strip():
                event=json.loads(line);latest[event['record_id']]=event
        review_source='legacy-jsonl'
    else:
        database=Database(database_path)
        with database.connect(read_only=True) as connection:
            latest=database.current_confirmations(connection)
        review_raw=compact([latest[rid] for rid in sorted(latest)]).encode('utf-8')
        review_source='mysql-shared-confirmations' if is_mysql_database(database_path) else 'sqlite-shared-confirmations'
    selected=[]; stale=blank=drafts=0
    with corpus_path.open(encoding='utf-8') as source:
        for line in source:
            if not line.strip():continue
            r=json.loads(line);event=latest.get(r['record_id'])
            if not event:continue
            if event['base_fingerprint']!=r['base_fingerprint']:
                stale+=1;continue
            if event['action']!='confirm':
                drafts+=1;continue
            if not event['value'].strip():
                blank+=1;continue
            selected.append((r,event))
    pointer=json.loads((root/'data/ocr/snapshots/current.json').read_text(encoding='utf-8'))
    snapshot_id=pointer['snapshot_id']
    ocr_path=root/'data/ocr/snapshots'/snapshot_id/'ocr.jsonl'
    wanted={r['record_id'] for r,e in selected};ocr={}
    with ocr_path.open(encoding='utf-8') as source:
        for line in source:
            item=json.loads(line)
            if item['record_id'] in wanted:ocr[item['record_id']]=item
    missing=wanted-ocr.keys()
    if missing:raise ValueError(f'缺少独立OCR来源：{sorted(missing)[:5]}')
    # Validate image paths before creating an export directory.
    images={}
    for r,e in selected:
        path=(root/r['crop_path']).absolute()
        if '..' in path.parts or not path.is_relative_to(root) or not path.is_file():
            raise ValueError(f'切片路径不存在或越界：{path}')
        images[r['record_id']]=path
    stamp=datetime.now(timezone(timedelta(hours=8))).strftime('%Y%m%d_%H%M%S_%f')
    output=Path(output).absolute() if output else root/'deliverables'/f'人工确认_{stamp}'
    output.mkdir(parents=True,exist_ok=False)
    (output/'图片').mkdir()
    marker=output/'导出未完成.txt';marker.write_text('导出中；此文件消失后方可交付。',encoding='utf-8')
    csv_path=output/'已确认词汇.csv';rows=[]
    for r,e in selected:
        rid=r['record_id'];candidate=ocr[rid].get('agent_candidate')
        # Postprocess the independent agent candidate, never the human working value.
        result=postprocess(candidate,r.get('dialect_id')) if candidate is not None else None
        image=f'图片/{rid}{images[rid].suffix}'
        shutil.copyfile(images[rid],output/image)
        rows.append(dict(zip(FIELDS,[rid,r.get('book_entry_id'),r.get('headword_raw'),r.get('dialect_id'),
            r.get('dialect_name'),r.get('pdf_page'),r.get('printed_page'),candidate,
            result['value'] if result else '',e['value'],ocr[rid].get('reviewer',''),
            '未形成候选' if candidate is None else '空串' if candidate=='' else '有候选',PIPELINE,
            compact(result['changes'] if result else []),compact(result['warnings'] if result else []),
            '/?' in e['value'],e.get('reviewer',''),e.get('timestamp',''),e.get('note',''),
            e['revision'],r['base_fingerprint'],image,compact(r.get('bbox_image')),compact(r.get('polygon_image'))])))
    with csv_path.open('w',encoding='utf-8-sig',newline='') as target:
        writer=csv.DictWriter(target,fieldnames=FIELDS);writer.writeheader();writer.writerows(rows)
    with csv_path.open(encoding='utf-8-sig',newline='') as source:
        assert list(csv.DictReader(source))==[{k:'' if v is None else str(v) for k,v in row.items()} for row in rows]
    summary=dict(exported_at=datetime.now(timezone(timedelta(hours=8))).isoformat(),records=len(rows),
        doubtful=sum('/?' in e['value'] for r,e in selected),excluded_blank_confirmations=blank,
        excluded_stale_reviews=stale,excluded_drafts=drafts,ocr_snapshot_id=snapshot_id,
        postprocessing=PIPELINE,review_source=review_source,reviews_sha256=hashlib.sha256(review_raw).hexdigest(),
        csv_sha256=hashlib.sha256(csv_path.read_bytes()).hexdigest())
    (output/'导出清单.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (output/'说明.md').write_text('CSV为UTF-8 with BOM，一行一个已人工确认且当前人工读音非空的来源格。人工存疑仍计入；草稿及来源指纹冲突不导出。\n\n'
        '“ChatGPT识别结果_后处理前”取独立OCR快照中的agent复核候选（不是人工工作表或本机OCR）；识别者另列，不能把其他模型冒称ChatGPT。'
        '“后处理后结果”对该候选运行当前规则，保留变更和告警；“人工识别结果”取最新有效确认值，原样保留。未形成候选与空串由候选状态区分。\n\n'
        '图片链接相对于此文件夹。重新运行 scripts/export_confirmed.py 创建新快照，不覆盖旧交付或任何原始/人工数据。\n',encoding='utf-8')
    marker.unlink()
    return output,summary


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,help='新建导出文件夹；须不存在。默认在deliverables下按时间新建。')
    parser.add_argument('--database',help='SQLite 文件路径或 mysql:库名；省略时使用本地 JSONL')
    args=parser.parse_args()
    folder,summary=export(output=args.output,database_path=args.database)
    print(folder)
    print(json.dumps(summary,ensure_ascii=False))
