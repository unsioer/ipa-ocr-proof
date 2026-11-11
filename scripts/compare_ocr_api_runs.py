# -*- coding: utf-8 -*-
"""Compare frozen API runs on the same reference, prompt, and successful cells."""
import argparse
import collections
import json
from pathlib import Path

from benchmark_ocr_api import read_rows, score, digest
from postprocess_ipa import postprocess
from evaluate_confirmed import nfd_cer
from evaluate_confirmed import write_csv


def compare_runs(folders,output):
    models={};latest={};identities=[];rows=None;coverage=[];model_images={}
    for folder in folders:
        manifest=json.loads((folder/'manifest.json').read_text(encoding='utf-8'));identity=manifest['identity'];identities.append(identity)
        if manifest['reference_export_sha256']!=digest((folder/'reference.csv').read_bytes()):raise ValueError('reference snapshot changed')
        current=read_rows(folder/'reference.csv')
        if rows is not None and rows!=current:raise ValueError('runs have different reference snapshots/order')
        rows=current
        events=[json.loads(line) for line in (folder/'events.jsonl').read_text(encoding='utf-8').splitlines() if line.strip()]
        for model in identity['config']['models']:
            mid=model['id']
            if mid in models:raise ValueError('duplicate model id')
            models[mid]=dict(config=model,run=str(folder))
            model_images[mid]={s['record_id']:s for s in identity['selection']}
            ev=[e for e in events if e['model_id']==mid]
            for e in ev:latest[mid,e['record_id']]=e
            calls=[e for e in ev if e.get('event_type')!='offline_reparse']
            total_tokens=missing_usage=0
            for event in calls:
                usage=event.get('usage')
                if not usage and event.get('response_file'):
                    try:usage=json.loads((folder/event['response_file']).read_text(encoding='utf-8')).get('usage')
                    except (ValueError,OSError):pass
                if usage and any(k in usage for k in ['total_tokens','input_tokens','prompt_tokens']):
                    total_tokens+=usage.get('total_tokens') or (usage.get('input_tokens',usage.get('prompt_tokens',0))+usage.get('output_tokens',usage.get('completion_tokens',0)))
                else:missing_usage+=1
            coverage.append(dict(model_id=mid,requested=model['model'],run=str(folder),calls=len(calls),offline_reparses=len(ev)-len(calls),
                reported_total_tokens=total_tokens,calls_without_reported_usage=missing_usage,
                reported_elapsed_seconds=sum(e.get('elapsed_seconds',0) for e in calls)))
    for identity in identities[1:]:
        for key in ['source_sha256','prompt','postprocessing','postprocessing_code_sha256','phonology_reference_sha256','phonology_rules_sha256']:
            if identity[key]!=identities[0][key]:raise ValueError(f'run mismatch: {key}')
    certain={r['record_id'] for r in rows if '/?' not in r['人工识别结果'] and '[?]' not in r['人工识别结果'] and r['人工存疑']!='True'}
    success={mid:{r['record_id'] for r in rows if latest.get((mid,r['record_id']),{}).get('status')=='success'} for mid in models}
    common=certain.intersection(*success.values());metrics=[];confusion_rows=[]
    for mid in models:
        for subset in ['common','successful']:
            ids=common if subset=='common' else certain & success[mid]
            for group in ['all','pilot','later']:
                selected={r['record_id'] for r in rows if r['record_id'] in ids and (group=='all' or (int(r['PDF页'])<=31)==(group=='pilot'))}
                for stage in ['before','after']:
                    result,confusions=score(rows,latest,mid,stage,selected)
                    metrics.append(dict(model_id=mid,subset=subset,group=group,stage=stage,**result))
                    if subset=='common' and group=='all':
                        for (category,ref,hyp),count in confusions.most_common():confusion_rows.append(dict(model_id=mid,stage=stage,category=category,reference=ref,prediction=hyp,count=count))
    for c in coverage:
        c['selected_cells']=len(rows);c['success_cells']=len(success[c['model_id']]);c['failed_or_unrun_cells']=len(rows)-c['success_cells']
        entry=next(m for m in metrics if m['model_id']==c['model_id'] and m['subset']=='successful' and m['group']=='all' and m['stage']=='after')
        c['end_to_end_exact_after']=entry['exact_cells']/len(certain) if certain else None
    baseline={}
    if rows and 'ChatGPT识别结果_后处理前' in rows[0]:
        baseline_events={('historical-agent-workflow',r['record_id']):dict(ocr_raw=r['ChatGPT识别结果_后处理前']) for r in rows}
        for stage in ['before','after']:
            baseline[stage]=score(rows,baseline_events,'historical-agent-workflow',stage,common)[0]
    gemini_pair={}
    pair_models=['vapi-gemini-3_8-flash','qfg-gemini-3_8-flash']
    if all(mid in models for mid in pair_models):
        pair_ids=certain.intersection(*(success[mid] for mid in pair_models))
        for mid in pair_models:
            gemini_pair[mid]={stage:score(rows,latest,mid,stage,pair_ids)[0] for stage in ['before','after']}
    output.mkdir(parents=True,exist_ok=True)
    predictions=[]
    for mid,model in models.items():
        for r in rows:
            event=latest.get((mid,r['record_id']),{});ok=event.get('status')=='success';raw=event.get('ocr_raw') if ok else None
            post=postprocess(raw,r.get('调查点编号')) if ok else None
            response=Path(model['run'])/event['response_file'] if event.get('response_file') else None
            predictions.append(dict(model_id=mid,record_id=r['record_id'],编号=r['编号'],词目=r.get('词目',''),调查点=r['调查点名称'] if '调查点名称' in r else '',PDF页=r['PDF页'],status=event.get('status','unrun'),
                ocr_raw=raw,postprocessed=post['value'] if post else None,human_reference=r['人工识别结果'],reference_uncertain=r['record_id'] not in certain,
                nfd_cer_before=nfd_cer(r['人工识别结果'],raw)['cer'] if ok else None,nfd_cer_after=nfd_cer(r['人工识别结果'],post['value'])['cer'] if ok else None,
                extraction_policy=event.get('extraction_policy','strict_json' if ok else ''),response_file=str(response) if response else '',response_sha256=digest(response.read_bytes()) if response else '',
                image=model_images[mid][r['record_id']]['image'],image_sha256=model_images[mid][r['record_id']]['image_sha256'],postprocessing_changes=json.dumps(post['changes'],ensure_ascii=False) if post else '',postprocessing_warnings=json.dumps(post['warnings'],ensure_ascii=False) if post else ''))
    write_csv(output/'模型识别结果.csv',predictions,list(predictions[0]))
    (output/'comparison.json').write_text(json.dumps(dict(reference_cells=len(rows),certain_cells=len(certain),common_certain_cells=len(common),models=models,coverage=coverage,metrics=metrics,historical_agent_workflow_baseline=baseline,gemini_source_comparison=gemini_pair),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    flat=[]
    for m in metrics:
        r={k:m[k] for k in ['model_id','subset','group','stage','cells','exact_cells','exact_cell_accuracy','nfd_cer']}
        r.update({'nfd_'+k:v for k,v in m['nfd_cer_counts'].items()})
        for category in ['letter','diacritic','tone']:
            for key in ['reference_units','errors','unit_accuracy']:r[category+'_'+key]=m[key].get(category,0 if key!='unit_accuracy' else None)
        flat.append(r)
    write_csv(output/'模型准确率.csv',flat,list(flat[0]))
    write_csv(output/'调用覆盖.csv',coverage,list(coverage[0]))
    write_csv(output/'模型混淆.csv',confusion_rows,['model_id','stage','category','reference','prediction','count'])
    report=['# 本机Magpie多模型OCR实验','',f'固定人工参考{len(rows)}格，排除{len(rows)-len(certain)}格人工存疑，确定参考{len(certain)}格。所有模型共同成功的确定参考为{len(common)}格。',
        '', '所有API模型接收同一固定提示词和同一切片，不提供旧OCR或人工答案。请求参数随模型保存在清单；不同推理配置不能解读成完全相同计算预算。',
        '', '| 模型 | 返回成功 | 已记录请求尝试 | 后处理后端到端整格一致率 |','|---|---:|---:|---:|']
    percent=lambda x:'未评估' if x is None else f'{x:.2%}'
    for c in coverage:report.append(f'| {c["model_id"]} | {c["success_cells"]}/{len(rows)} | {c["calls"]} | {percent(c["end_to_end_exact_after"])} |')
    report+=['','## 共同成功样本（公平比较）','', '| 模型 | 阶段 | 整格一致率 | 字母1−编辑率（错数） | 附标1−编辑率（错数） | 调值数字1−编辑率（错数） |','|---|---|---:|---:|---:|---:|']
    for m in metrics:
        if m['subset']!='common' or m['group']!='all':continue
        parts=[m['model_id'],m['stage'],percent(m['exact_cell_accuracy'])]
        parts.extend(percent(m['unit_accuracy'][k])+f'（{m["errors"].get(k,0)}）' for k in ['letter','diacritic','tone'])
        report.append('| '+' | '.join(parts)+' |')
    report+=['','## NFD CER（共同成功样本，越低越好）','', '| 模型 | 后处理前 | 后处理后 |','|---|---:|---:|']
    for mid in models:
        values=[next(m for m in metrics if m['model_id']==mid and m['subset']=='common' and m['group']=='all' and m['stage']==stage)['nfd_cer'] for stage in ['before','after']]
        report.append('| '+' | '.join([mid,*[percent(x) for x in values]])+' |')
    if baseline:
        report+=['','## 历史agent工作流结果（独立参考组）','',
            '此组取旧导出中的历史agent复核候选，含Codex与GLM等署名，前24词曾参考人工录入；并不等于GPT-6.1-sol的一次裸API输出。agent流程使用原页/上下文并有二读复核，新API组仅看单格切片。两组身份、输入条件和复核次数均不同，不能把差值直接归因为模型能力差距。',
            '',f'在相同{len(common)}格参考范围内，历史工作流整格一致率：{percent(baseline["before"]["exact_cell_accuracy"])}→{percent(baseline["after"]["exact_cell_accuracy"])}；NFD CER：{percent(baseline["before"]["nfd_cer"])}→{percent(baseline["after"]["nfd_cer"])}。',
            '', 'OpenAI API组如存在，单独标为`openai-gpt-6_1-sol-api`，通过`openai/gpt-6.1-sol`路由，绝不回填或改名成历史agent结果。']
    if gemini_pair:
        report+=['','## Gemini同名模型：中转源成对比较','',
            '此节仅取两路Gemini共同成功且人工确定的样本，分母可大于八组总表，不能混用百分比。输入图片和发送到本机网关的固定提示、none推理请求参数均相同；上游协议转换由Magpie/来源服务处理。',
            '', '| 来源 | 样本数 | 前CER | 后CER | 后整格一致率 |','|---|---:|---:|---:|---:|']
        pair_csv=[]
        for mid,stages in gemini_pair.items():
            b=stages['before'];a=stages['after']
            report.append(f'| {mid} | {a["cells"]} | {percent(b["nfd_cer"])} | {percent(a["nfd_cer"])} | {percent(a["exact_cell_accuracy"])} |')
            pair_csv.append(dict(model_id=mid,cells=a['cells'],nfd_cer_before=b['nfd_cer'],nfd_cer_after=a['nfd_cer'],exact_cell_accuracy_before=b['exact_cell_accuracy'],exact_cell_accuracy_after=a['exact_cell_accuracy']))
        write_csv(output/'Gemini来源对比.csv',pair_csv,list(pair_csv[0]))
    report+=['','CER按NFD码位序列的无权重Levenshtein距离计算，(S+D+I)/参考字符数，按字符总数微平均；忽略空白及零宽空格，其他编码不折叠。分类指标按基字及其附标对齐，独立于CER；汉字说明/“或”计入其他文字，不计IPA字母；上标修饰字母计附标。1−编辑错误率可能因多识而低于0，此时应直接看错误数及CER，不能视为概率。声调按数字，不是按整个调型。失败/未运行单列，不作空白；端到端整格一致率将其算作未正确完成。完整分类数和前24词/后续样本分组见CSV/JSON。',
        '', '人工参考来自旧候选上人工审核的选择样本，存在审核及样本选择偏差。新模型没有看到参考答案，但这仍不是全书随机抽样金标准。未经人工逐格对图的新API候选不能标为人工审定。',
        '', '模型名称与来源按本机Magpie路由及返回标识记录；未独立验证第三方中转背后的实际模型版本。已记录请求尝试不含中断时尚未落盘的在途请求，不能据此计算精确账单。',
        '', 'HY4按用户要求暂缓。所有已落盘原始响应、错误、用量、模型返回名和请求哈希均在各自run目录保留，原书、旧OCR及人工修订不回写。','']
    (output/'实验报告.md').write_text('\n'.join(report),encoding='utf-8')
    return dict(cells=len(rows),common_certain=len(common),coverage=coverage)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('runs',type=Path,nargs='+');parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();print(json.dumps(compare_runs([p.absolute() for p in args.runs],args.output.absolute()),ensure_ascii=False))
