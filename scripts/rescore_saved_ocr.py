# -*- coding: utf-8 -*-
"""Offline rescore saved API candidates with current postprocessing; no requests."""
import argparse
import json
from pathlib import Path
from benchmark_ocr_api import read_rows, score, digest, dump
from postprocess_ipa import postprocess, PIPELINE
from evaluate_confirmed import write_csv

ROOT=Path(__file__).absolute().parents[1]


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--source',type=Path,default=ROOT/'reports/api-benchmark-20261109/模型识别结果.csv')
    p.add_argument('--reference',type=Path,default=ROOT/'data/api_benchmarks/glm53flash-low-full-20261109/reference.csv')
    p.add_argument('--output',type=Path,default=ROOT/'reports/api-benchmark-20261109-v10-final')
    args=p.parse_args()
    if args.output.exists():raise FileExistsError('Choose a new output directory')
    records=read_rows(args.source);rows=read_rows(args.reference)
    models=sorted({r['model_id'] for r in records});latest={};success={m:set() for m in models}
    by_id={r['record_id']:r for r in rows};changes=[]
    for r in records:
        if r['status']!='success':continue
        key=(r['model_id'],r['record_id'])
        if key in latest:raise ValueError('duplicate model/record')
        latest[key]={'ocr_raw':r['ocr_raw']};success[key[0]].add(key[1])
        post=postprocess(r['ocr_raw'],by_id[key[1]].get('调查点编号'))
        old=r['postprocessed'];r['postprocessed_previous']=old;r['postprocessed']=post['value'];r['postprocessing_pipeline']=PIPELINE
        r['postprocessing_changes']=json.dumps(post['changes'],ensure_ascii=False)
        r['postprocessing_warnings']=json.dumps(post['warnings'],ensure_ascii=False)
        # Prior per-cell CER belongs to v9; explicitly recompute, never relabel it.
        from evaluate_confirmed import nfd_cer
        r['nfd_cer_after']=nfd_cer(by_id[key[1]]['人工识别结果'],post['value'])['cer']
        if old!=post['value']:changes.append(dict(model_id=key[0],record_id=key[1],ocr_raw=r['ocr_raw'],previous=old,current=post['value']))
    certain={r['record_id'] for r in rows if '/?' not in r['人工识别结果'] and '[?]' not in r['人工识别结果'] and r['人工存疑']!='True'}
    common=certain.intersection(*success.values());metrics=[];flat=[]
    for mid in models:
        for subset,ids in [('common',common),('successful',certain & success[mid])]:
            for stage in ['before','after']:
                result,_=score(rows,latest,mid,stage,ids)
                metrics.append(dict(model_id=mid,subset=subset,stage=stage,**result))
                m=dict(model_id=mid,subset=subset,stage=stage,cells=result['cells'],exact_cell_accuracy=result['exact_cell_accuracy'],nfd_cer=result['nfd_cer'])
                m.update({'cer_'+k:v for k,v in result['nfd_cer_counts'].items()})
                for cat in ['letter','diacritic','tone']:m[cat+'_errors']=result['errors'].get(cat,0)
                flat.append(m)
    args.output.mkdir(parents=True)
    write_csv(args.output/'模型识别结果.csv',records,list(dict.fromkeys(k for r in records for k in r)))
    write_csv(args.output/'准确率.csv',flat,list(flat[0]))
    write_csv(args.output/'新增规则变化.csv',changes,['model_id','record_id','ocr_raw','previous','current'])
    dump(args.output/'evaluation.json',dict(postprocessing=PIPELINE,postprocessing_sha256=digest((ROOT/'scripts/postprocess_ipa.py').read_bytes()),source_sha256=digest(args.source.read_bytes()),reference_sha256=digest(args.reference.read_bytes()),common_cells=len(common),changed_predictions=len(changes),metrics=metrics))
    lines=['# 已保存API结果：v10离线重评','',f'没有新增API请求；原run和v9报告保留。固定1043格，八组共同成功且人工确定{len(common)}格。新增ASCII调值转上标，A/E转换沿用既有规则。共{len(changes)}条预测的派生值变化。','', '| 模型 | CER前 | CER后 | 整格一致率后 |','|---|---:|---:|---:|']
    for mid in models:
        a=next(m for m in metrics if m['model_id']==mid and m['subset']=='common' and m['stage']=='before')
        b=next(m for m in metrics if m['model_id']==mid and m['subset']=='common' and m['stage']=='after')
        lines.append(f"| {mid} | {a['nfd_cer']:.2%} | {b['nfd_cer']:.2%} | {b['exact_cell_accuracy']:.2%} |")
    (args.output/'README.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print('\n'.join(lines))


if __name__=='__main__':main()
