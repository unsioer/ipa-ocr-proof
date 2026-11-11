# -*- coding: utf-8 -*-
"""Blind multimodel vision OCR requests and offline evaluation. Stdlib only.

Default run is a dry run. Network calls require --execute explicitly.
"""
import argparse
import base64
import collections
import csv
import hashlib
import json
import mimetypes
import os
import random
import re
import time
import threading
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from evaluate_confirmed import CATEGORIES, compare, nfd_cer, write_csv
from postprocess_ipa import PIPELINE, postprocess

ROOT=Path(__file__).absolute().parents[1]
PROMPT='''独立识别这张扫描表格单元格切片，只转写该格可见的记音内容。
保留字母、所有组合附标、送气撇号、上标调值、多读和原有标点，不依据语言知识纠正原书，不做规范化或后处理。
注意基字与下横线、下点、下圈、成音节、齿化、鼻化等附标的附着关系，区分ɣ/ɤ、u/ɯ、ɛ/e、ɪ/ɿ/ʅ、ᴀ/ɑ/a及卷舌字形。
原图空白时text为空串；无法识别的部分写[?]，不要猜补。只返回一个JSON对象：{"text":"原格转写"}。不要解释，不加Markdown围栏。'''


def digest(raw):return hashlib.sha256(raw).hexdigest()
def dump(path,value):path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def read_rows(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None


class ResponseDeadline(TimeoutError):
    def __init__(self,partial):
        super().__init__('response deadline exceeded')
        self.partial=partial


def read_body(response,timeout,started):
    chunks=[]
    while True:
        remaining=timeout-(time.perf_counter()-started)
        if remaining<=0:raise ResponseDeadline(b''.join(chunks))
        sock=getattr(getattr(getattr(response,'fp',None),'raw',None),'_sock',None)
        if sock is not None:sock.settimeout(remaining)
        reader=getattr(response,'read1',None)
        if reader is None:return response.read()
        try:chunk=reader(65536)
        except TimeoutError:raise ResponseDeadline(b''.join(chunks))
        if not chunk:return b''.join(chunks)
        chunks.append(chunk)


def load_config(path):
    config=json.loads(path.read_text(encoding='utf-8'))
    if set(config)-{'models','timeout_seconds','max_attempts','request_interval_seconds','workers'}:raise ValueError('配置含未知字段；不得保存明文密钥')
    if not config.get('models'):raise ValueError('至少配置一个模型')
    ids=set()
    for model in config['models']:
        if not re.fullmatch(r'[A-Za-z0-9_-]{1,64}',model['id']) or model['id'] in ids:raise ValueError('模型id须唯一且仅含字母数字下划线短横线')
        ids.add(model['id']);url=urlsplit(model['base_url'])
        if url.scheme not in ('https','http') or not url.hostname or url.username or url.password or url.query or url.fragment:raise ValueError('base_url不得包含认证信息、查询串或片段')
        if url.scheme=='http' and url.hostname not in ('127.0.0.1','localhost','::1'):raise ValueError('远程API须使用HTTPS')
        if model.get('api','chat_completions') not in ('chat_completions','responses'):raise ValueError('api须为chat_completions或responses')
        if not model.get('model') or not model.get('api_key_env'):raise ValueError('缺少model或api_key_env')
        if set(model)-{'id','base_url','model','api_key_env','api','detail','parameters'}:raise ValueError('模型配置含未知字段；只允许环境变量密钥')
        if set(model.get('parameters',{})) & {'model','messages','input','stream','store','tools','previous_response_id'}:raise ValueError('parameters不得覆盖请求结构或启用工具')
    if not 1<=config.get('workers',1)<=8:raise ValueError('workers must be between 1 and 8')
    if not 1<=config.get('max_attempts',1)<=5:raise ValueError('max_attempts须为1至5')
    if config.get('timeout_seconds',120)<=0 or config.get('request_interval_seconds',1)<0:raise ValueError('超时或间隔无效')
    return config


def payload(model,image):
    mime=mimetypes.guess_type(image.name)[0]
    if mime not in ('image/png','image/jpeg','image/webp','image/gif'):raise ValueError('不支持的图片格式')
    uri='data:'+mime+';base64,'+base64.b64encode(image.read_bytes()).decode('ascii')
    body=dict(model=model['model'],stream=False,store=False,**model.get('parameters',{}))
    if model.get('api','chat_completions')=='responses':
        body['input']=[dict(role='user',content=[dict(type='input_text',text=PROMPT),dict(type='input_image',image_url=uri,detail=model.get('detail','high'))])]
        suffix='/responses'
    else:
        body['messages']=[dict(role='user',content=[dict(type='text',text=PROMPT),dict(type='image_url',image_url=dict(url=uri,detail=model.get('detail','high')))])]
        suffix='/chat/completions'
    return model['base_url'].rstrip('/')+suffix,body


def extract(response,api):
    if api=='responses':
        if response.get('status') not in (None,'completed'):raise ValueError('response未完成或被截断')
        text=''.join(c.get('text','') for item in response.get('output',[]) if item.get('type')=='message' for c in item.get('content',[]) if c.get('type')=='output_text')
    else:
        choice=response['choices'][0]
        if choice.get('finish_reason')!='stop':raise ValueError('completion未正常结束（截断/拒绝/工具调用）')
        text=choice['message'].get('content')
        if not isinstance(text,str):raise ValueError('没有文本回答')
    value,_=decode_transcription(text)
    return text,value


def decode_transcription(text):
    content=text.strip()
    if content.startswith('```') and content.endswith('```'):
        content=re.sub(r'^```(?:json)?\s*','',content)[:-3].strip()
    try:
        value=json.loads(content)
        if isinstance(value,dict) and isinstance(value.get('text'),str):return value['text'],'strict_json'
    except ValueError:pass
    # Some providers prepend explanations despite the fixed JSON-only prompt.
    # Recover only an unambiguous JSON answer, never choose by human reference.
    decoder=json.JSONDecoder();candidates=[]
    for match in re.finditer(r'\{',content):
        try:
            value,end=decoder.raw_decode(content[match.start():])
            if isinstance(value,dict) and isinstance(value.get('text'),str):candidates.append((match.start(),match.start()+end,value['text']))
        except ValueError:pass
    unique={c[2] for c in candidates}
    if len(unique)==1:return next(iter(unique)),'unique_json_in_explanation'
    markers=list(re.finditer(r'(?:最终答案|最终结果|final answer)\s*[:：]?',content,re.I))
    if markers:
        final=[c for c in candidates if c[0]>=markers[-1].end()]
        if len(final)==1 and not content[final[0][1]:].strip().strip('`').strip():return final[0][2],'explicit_final_json'
    raise ValueError('输出没有唯一JSON答案，或多个候选相互冲突')


def prepare(source,config,limit,seed):
    rows=read_rows(source)
    if not rows or len({r['record_id'] for r in rows})!=len(rows):raise ValueError('数据为空或来源格ID重复')
    if limit<0:raise ValueError('limit须非负；0表示全量')
    if limit:rows=random.Random(seed).sample(rows,min(limit,len(rows)))
    samples=[]
    for r in rows:
        if not re.fullmatch(r'[A-Za-z0-9_-]+',r['record_id']):raise ValueError('非法record_id')
        image=(source.parent/r['图片链接']).absolute()
        if not image.is_file():raise ValueError(f'图片不存在：{image}')
        samples.append(dict(record_id=r['record_id'],image=str(image),image_sha256=digest(image.read_bytes())))
    identity=dict(schema=1,source_sha256=digest(source.read_bytes()),config=config,prompt=PROMPT,
        selection=samples,postprocessing=PIPELINE,postprocessing_code_sha256=digest((ROOT/'scripts/postprocess_ipa.py').read_bytes()),
        phonology_reference_sha256=digest((ROOT/'data/excel_csv/音系.csv').read_bytes()),
        phonology_rules_sha256=digest((ROOT/'data/phonology_rules.json').read_bytes()),
        client_code_sha256=digest(Path(__file__).read_bytes()))
    return rows,identity


def run(source,config_path,folder,limit=20,seed=42,execute=False):
    config=load_config(config_path);rows,identity=prepare(source,config,limit,seed)
    print(f'{len(rows)}格 × {len(config["models"])}模型 = {len(rows)*len(config["models"])}个来源格请求；每请求最多{config.get("max_attempts",1)}次尝试。')
    if not execute:
        print('DRY RUN：配置、图片已检查；未读取密钥、未联网、未创建结果。使用--execute才会调用API。')
        return
    keys={m['id']:os.environ.get(m['api_key_env'],'') for m in config['models']}
    if not all(keys.values()):raise ValueError('缺少模型配置指定的密钥环境变量')
    folder.mkdir(parents=True,exist_ok=True)
    lock=folder/'.run.lock'
    with lock.open('x',encoding='utf-8') as f:f.write(str(os.getpid()))
    try:
        manifest_path=folder/'manifest.json'
        if manifest_path.exists():
            existing=json.loads(manifest_path.read_text(encoding='utf-8'))
            if existing['identity']!=identity:raise ValueError('配置/数据/图片/代码/后处理已变，请新建run目录')
            if existing.get('reference_export_sha256')!=digest((folder/'reference.csv').read_bytes()):raise ValueError('冻结人工参考文件已改变，停止调用')
        else:
            if any(p.name!='.run.lock' for p in folder.iterdir()):raise ValueError('新run目录须为空')
            dump(manifest_path,dict(created_at=datetime.now(timezone.utc).isoformat(),identity=identity))
            write_csv(folder/'reference.csv',rows,list(rows[0]))
            # Keep the reference-file hash outside request identity for resume.
            dump(manifest_path,dict(created_at=datetime.now(timezone.utc).isoformat(),identity=identity,
                reference_export_sha256=digest((folder/'reference.csv').read_bytes())))
        events_path=folder/'events.jsonl';success=set()
        events=[]
        if events_path.exists():
            for line in events_path.read_text(encoding='utf-8').splitlines():
                if line.strip():events.append(json.loads(line))
            success={(e['model_id'],e['record_id']) for e in events if e['status']=='success'}
        write_lock=threading.Lock()
        def process(model,sample):
            opener=build_opener(NoRedirect())
            target=folder/model['id']
            rid=sample['record_id'];key=model['id'],rid
            if key in success:return
            previous=sum(e['model_id']==model['id'] and e['record_id']==rid and e.get('event_type')!='offline_reparse' for e in events)
            for attempt in range(previous+1,config.get('max_attempts',1)+1):
                url,body=payload(model,Path(sample['image']));body_raw=json.dumps(body,ensure_ascii=False).encode('utf-8')
                e=dict(model_id=model['id'],model_requested=model['model'],record_id=rid,attempt=attempt,
                    timestamp=datetime.now(timezone.utc).isoformat(),image_sha256=sample['image_sha256'],request_sha256=digest(body_raw),status='failed')
                started=time.perf_counter();raw=b'';secret=keys[model['id']]
                try:
                    req=Request(url,body_raw,{'Content-Type':'application/json','Authorization':'Bearer '+secret})
                    with opener.open(req,timeout=config.get('timeout_seconds',120)) as response:
                        e['http_status']=response.status;raw=read_body(response,config.get('timeout_seconds',120),started);e['request_id']=response.headers.get('x-request-id')
                    data=json.loads(raw);answer,prediction=extract(data,model.get('api','chat_completions'))
                    e.update(status='success',response_text=answer,ocr_raw=prediction,extraction_policy=decode_transcription(answer)[1],model_returned=data.get('model'),usage=data.get('usage'),response_id=data.get('id'))
                except HTTPError as error:
                    e.update(http_status=error.code,error_type='http_error');raw=error.read()
                except (URLError,TimeoutError,OSError) as error:
                    e.update(error_type=type(error).__name__)
                    if hasattr(error,'partial'):raw=error.partial
                except (ValueError,KeyError,IndexError,TypeError) as error:
                    e.update(error_type='invalid_response',error=str(error))
                e['elapsed_seconds']=round(time.perf_counter()-started,3)
                # Do not store authorization headers or request image base64. Redact
                # accidental key echoes while retaining response content otherwise.
                response_path=target/f'{rid}-attempt{attempt}.response.txt'
                response_path.write_bytes(raw.replace(secret.encode(),b'[REDACTED]'))
                e['response_file']=response_path.relative_to(folder).as_posix()
                line=json.dumps(e,ensure_ascii=False).replace(secret,'[REDACTED]')
                with write_lock:
                    with events_path.open('a',encoding='utf-8') as f:f.write(line+'\n');f.flush()
                    events.append(json.loads(line))
                print(model['id'],rid,e['status'],flush=True)
                time.sleep(config.get('request_interval_seconds',1))
                if e['status']=='success':success.add(key);break
        jobs=[]
        for model in config['models']:
            (folder/model['id']).mkdir(exist_ok=True)
            jobs.extend((model,sample) for sample in identity['selection'])
        with ThreadPoolExecutor(max_workers=config.get('workers',1)) as pool:
            futures=[pool.submit(process,model,sample) for model,sample in jobs]
            for future in futures:future.result()
        evaluate_run(folder)
    finally:lock.unlink()


def score(rows,latest,model_id,stage,ids):
    denominator=collections.Counter();errors=collections.Counter();exact=0;confusions=collections.Counter();cer_counts=collections.Counter()
    for r in rows:
        rid=r['record_id']
        if rid not in ids:continue
        event=latest[model_id,rid];value=event['ocr_raw']
        if stage=='after':value=postprocess(value,r.get('调查点编号'))['value']
        denom,ops=compare(r['人工识别结果'],value);denominator.update(denom);errors.update(e['category'] for e in ops)
        cer=nfd_cer(r['人工识别结果'],value);cer_counts.update({k:cer[k] for k in ['reference_chars','hypothesis_chars','substitutions','deletions','insertions','errors']})
        exact+=value==r['人工识别结果']
        confusions.update((e['category'],e['expected'],e['actual']) for e in ops)
    result=dict(cells=len(ids),exact_cells=exact,exact_cell_accuracy=exact/len(ids) if ids else None,reference_units=denominator,errors=errors,
        unit_accuracy={k:1-errors[k]/denominator[k] if denominator[k] else None for k in CATEGORIES},
        nfd_cer_counts=cer_counts,nfd_cer=cer_counts['errors']/cer_counts['reference_chars'] if cer_counts['reference_chars'] else None)
    return result,confusions


def evaluate_run(folder):
    manifest=json.loads((folder/'manifest.json').read_text(encoding='utf-8'));identity=manifest['identity']
    if manifest.get('reference_export_sha256')!=digest((folder/'reference.csv').read_bytes()):raise ValueError('冻结人工参考文件已改变，停止评估')
    if identity['postprocessing']!=PIPELINE or identity['postprocessing_code_sha256']!=digest((ROOT/'scripts/postprocess_ipa.py').read_bytes()) or identity['phonology_reference_sha256']!=digest((ROOT/'data/excel_csv/音系.csv').read_bytes()) or identity['phonology_rules_sha256']!=digest((ROOT/'data/phonology_rules.json').read_bytes()):
        raise ValueError('后处理或参考规则已变；请保留原run并用原版本评估，禁止静默混用')
    rows=read_rows(folder/'reference.csv');latest={}
    if (folder/'events.jsonl').exists():
        for line in (folder/'events.jsonl').read_text(encoding='utf-8').splitlines():
            if line.strip():
                event=json.loads(line);latest[event['model_id'],event['record_id']]=event
    models=identity['config']['models'];certain={r['record_id'] for r in rows if '/?' not in r['人工识别结果'] and '[?]' not in r['人工识别结果'] and r['人工存疑']!='True'}
    successes={m['id']:{r['record_id'] for r in rows if latest.get((m['id'],r['record_id']),{}).get('status')=='success'} for m in models}
    common=certain.intersection(*(successes.values()));summary={};predictions=[];confusion_rows=[]
    for model in models:
        mid=model['id'];eligible=certain & successes[mid]
        item=dict(selected_cells=len(rows),successful_cells=len(successes[mid]),failed_or_unrun_cells=len(rows)-len(successes[mid]),uncertain_reference_cells=len(rows)-len(certain),certain_cells=len(certain))
        for scope,ids in [('successful_certain',eligible),('common_successful_certain',common)]:
            for stage in ('before','after'):
                metrics,confusions=score(rows,latest,mid,stage,ids);item[scope+':'+stage]=metrics
                if scope=='successful_certain':
                    for (kind,expected,actual),count in confusions.most_common():confusion_rows.append(dict(model_id=mid,stage=stage,category=kind,reference=expected,prediction=actual,count=count))
        # Completion-aware exact rate counts failures/unrun as not correct; do not
        # present conditional success-only accuracy as full test accuracy.
        item['end_to_end_exact_after']=item['successful_certain:after']['exact_cells']/len(certain) if certain else None
        summary[mid]=item
        for r in rows:
            event=latest.get((mid,r['record_id']),{});ok=event.get('status')=='success';raw=event.get('ocr_raw') if ok else None
            result=postprocess(raw,r.get('调查点编号')) if ok else None
            before_errors=compare(r['人工识别结果'],raw)[1] if ok else None
            after_errors=compare(r['人工识别结果'],result['value'])[1] if ok else None
            predictions.append(dict(model_id=mid,record_id=r['record_id'],编号=r['编号'],调查点=r['调查点名称'],status=event.get('status','unrun'),
                ocr_raw=raw,postprocessed=result['value'] if result else None,reference=r['人工识别结果'],reference_uncertain=r['record_id'] not in certain,
                postprocessing_changes=json.dumps(result['changes'],ensure_ascii=False) if result else '',postprocessing_warnings=json.dumps(result['warnings'],ensure_ascii=False) if result else '',response_file=event.get('response_file',''),
                image_sha256=event.get('image_sha256',''),human_revision=r['人工修订号'],
                before_errors=json.dumps(before_errors,ensure_ascii=False),after_errors=json.dumps(after_errors,ensure_ascii=False)))
    dump(folder/'evaluation.json',dict(models=summary,common_certain_cells=len(common),policy='NFD evaluation; base+attached marks; exclude uncertain reference; report successes and common subset separately; failures/unrun count against end-to-end exact rate. New model only receives image and fixed prompt, never reference/OCR/human answer.'))
    write_csv(folder/'predictions.csv',predictions,list(predictions[0]))
    write_csv(folder/'confusions.csv',confusion_rows,['model_id','stage','category','reference','prediction','count'])
    report=['# 多模型API识别评估','', '先看调用成功率，再比较共同成功且人工确定的同一批格。不能将失败/未执行当成原书空白；没有结果时准确率显示未评估。',
        '', '| 模型 | 成功/选中 | 共同确定格 | 后处理前整格一致率 | 后处理后整格一致率 |','|---|---:|---:|---:|---:|']
    fmt=lambda v:'未评估' if v is None else f'{v:.2%}'
    for mid,item in summary.items():
        report.append(f'| {mid} | {item["successful_cells"]}/{item["selected_cells"]} | {len(common)} | {fmt(item["common_successful_certain:before"]["exact_cell_accuracy"])} | {fmt(item["common_successful_certain:after"]["exact_cell_accuracy"])} |')
    report+=['','## 共同成功且人工确定样本：分类准确率（括号为错误数）','', '| 模型 | 阶段 | 字母 | 附标 | 调值数字 |','|---|---|---:|---:|---:|']
    for mid,item in summary.items():
        for stage in ('before','after'):
            m=item['common_successful_certain:'+stage]
            cells=[fmt(m['unit_accuracy'][k])+f'（{m["errors"].get(k,0)}）' for k in ('letter','diacritic','tone')]
            report.append('| '+ ' | '.join([mid,stage,*cells])+' |')
    report+=['','## NFD CER（共同成功且人工确定样本，越低越好）','', '| 模型 | 后处理前 | 后处理后 |','|---|---:|---:|']
    for mid,item in summary.items():report.append(f'| {mid} | {fmt(item["common_successful_certain:before"]["nfd_cer"])} | {fmt(item["common_successful_certain:after"]["nfd_cer"])} |')
    report+=['','CER为NFD码位序列的无权重Levenshtein(S+D+I)/参考字符数，微平均；忽略空白/零宽空格，保留附标、标点及调值编码。CER和基字附标对齐的分类错误独立计算。字母/附标/调值数字的错误数、分母和准确率见evaluation.json；逐格候选及后处理见predictions.csv，混淆表见confusions.csv。人工参考来自既有确认快照；不是全书随机盲测，人工是在旧候选上审核，仍可能存在参考偏差。未执行真实API调用时不产生模型成绩。','']
    (folder/'evaluation.md').write_text('\n'.join(report),encoding='utf-8')
    return summary


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);sub=parser.add_subparsers(dest='command',required=True)
    call=sub.add_parser('run');call.add_argument('--csv',type=Path,required=True);call.add_argument('--config',type=Path,required=True);call.add_argument('--run-dir',type=Path,required=True)
    call.add_argument('--limit',type=int,default=20,help='固定seed随机抽样；0全量');call.add_argument('--seed',type=int,default=42);call.add_argument('--execute',action='store_true')
    ev=sub.add_parser('evaluate');ev.add_argument('--run-dir',type=Path,required=True)
    args=parser.parse_args()
    if args.command=='run':run(args.csv.absolute(),args.config.absolute(),args.run_dir.absolute(),args.limit,args.seed,args.execute)
    else:evaluate_run(args.run_dir.absolute())
