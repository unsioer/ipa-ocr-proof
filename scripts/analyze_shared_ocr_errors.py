# -*- coding: utf-8 -*-
"""Shared NFD edit positions between historical agent workflow and saved APIs."""
import collections
import json
import unicodedata as ud
from pathlib import Path
from benchmark_ocr_api import read_rows, digest, dump
from evaluate_confirmed import align, nfd_cer, write_csv
from postprocess_ipa import postprocess

ROOT=Path(__file__).absolute().parents[1]


def edits(reference, hypothesis):
    clean=lambda s:''.join(c for c in ud.normalize('NFD',s) if not c.isspace() and c!='\u200b')
    ref=clean(reference);hyp=clean(hypothesis);pos=0;gap_counts=collections.Counter();errors={}
    for a,b in align(ref,hyp):
        if a is None:
            key=('gap',pos,gap_counts[pos]);gap_counts[pos]+=1
        else:
            key=('ref',pos);pos+=1
        if a!=b:errors[key]=(a,b)
    assert len(errors)==nfd_cer(reference,hypothesis)['errors']
    return errors,len(ref)


def main():
    source=ROOT/'reports/api-benchmark-20261109-v10-final/模型识别结果.csv'
    reference=ROOT/'data/api_benchmarks/glm53flash-low-full-20261109/reference.csv'
    rows=read_rows(reference);predictions=read_rows(source)
    models=sorted({r['model_id'] for r in predictions})
    lookup={(r['model_id'],r['record_id']):r for r in predictions if r['status']=='success'}
    certain={r['record_id'] for r in rows if r['人工存疑']!='True' and '/?' not in r['人工识别结果'] and '[?]' not in r['人工识别结果']}
    common={rid for rid in certain if all((m,rid) in lookup for m in models)}
    stats=[];details=[]
    for group in ['all','pilot','later']:
        selected=[r for r in rows if r['record_id'] in common and (group=='all' or (int(r['PDF页'])<=31)==(group=='pilot'))]
        for stage in ['before','after']:
            counts={m:collections.Counter() for m in models+['ANY_API','ALL_APIS']};denom=chars=0
            for r in selected:
                rid=r['record_id'];gold=r['人工识别结果'];agent=r['ChatGPT识别结果_后处理前']
                if stage=='after':agent=postprocess(agent,r.get('调查点编号'))['value']
                ae,n=edits(gold,agent);denom+=len(ae);chars+=n
                overlap_sets=[];same_sets=[]
                for mid in models:
                    api=lookup[mid,rid]['ocr_raw' if stage=='before' else 'postprocessed']
                    be,_=edits(gold,api)
                    overlap=set(ae)&set(be);same={k for k in overlap if ae[k]==be[k]}
                    overlap_sets.append(overlap);same_sets.append(same)
                    counts[mid]['shared_position_errors']+=len(overlap);counts[mid]['identical_errors']+=len(same)
                    if group=='all':
                        for key,error in ae.items():
                            details.append(dict(stage=stage,model_id=mid,record_id=rid,position=json.dumps(key),reference=error[0],agent_prediction=error[1],api_error_at_position=key in be,api_prediction=be.get(key,(None,None))[1],identical_error=key in same))
                counts['ANY_API']['shared_position_errors']+=len(set.union(*overlap_sets))
                counts['ANY_API']['identical_errors']+=len(set.union(*same_sets))
                counts['ALL_APIS']['shared_position_errors']+=len(set.intersection(*overlap_sets))
                counts['ALL_APIS']['identical_errors']+=len(set.intersection(*same_sets))
            for mid,c in counts.items():
                stats.append(dict(group=group,stage=stage,model_id=mid,cells=len(selected),reference_chars=chars,agent_errors=denom,agent_cer=denom/chars if chars else None,**c,shared_position_fraction=c['shared_position_errors']/denom if denom else None,identical_error_fraction=c['identical_errors']/denom if denom else None))
    output=ROOT/'reports/shared-ocr-errors-20261111';output.mkdir(exist_ok=True)
    write_csv(output/'错误重叠.csv',stats,list(stats[0]))
    write_csv(output/'逐错误定位.csv',details,list(details[0]))
    dump(output/'summary.json',dict(source_sha256=digest(source.read_bytes()),reference_sha256=digest(reference.read_bytes()),stats=stats))
    lines=['# Agent与API的NFD字符错误重叠','', '固定1043格，排除人工存疑及任一API失败，八路共同成功且人工确定1025格。主表使用v10后处理结果；历史agent为混合来源复核工作流，不等于纯GPT-6.1-sol裸模型。', '', '分母为agent的NFD Levenshtein编辑错误数（S+D+I），不是错误格数。每个输出独立对齐人工参考，参考字符位置相同即同处错误；额外插入以参考间隙及间隙内次序定位。相同错误还要求错误输出相同（包括共同漏字）。对齐有歧义时沿用固定tie-break，因此指标不是唯一可能的语言学对齐。', '', '| API | 同处错误/agent错误 | 比例 | 相同错误输出/agent错误 | 比例 |','|---|---:|---:|---:|---:|']
    for s in stats:
        if s['group']=='all' and s['stage']=='after':lines.append(f"| {s['model_id']} | {s['shared_position_errors']}/{s['agent_errors']} | {s['shared_position_fraction']:.2%} | {s['identical_errors']}/{s['agent_errors']} | {s['identical_error_fraction']:.2%} |")
    lines+=['','ANY_API=至少一路API也出错；ALL_APIS=八路API全在该位置出错。相同错误输出的ALL要求八路均与agent给出同一错误。不能把ANY解读为所有模型共同出错。', '', 'CSV另分前24词pilot（曾参考人工输入）与later（独立OCR），并列后处理前/后。没有新增API调用，没有修改来源、人工值或OCR。']
    (output/'README.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print('\n'.join(lines))


if __name__=='__main__':main()
