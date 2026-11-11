"""Reparse saved HTTP-200 responses offline; validate request replay before resume."""
import argparse
import json
from datetime import datetime,timezone
from pathlib import Path
import benchmark_ocr_api as api


def reparse(folder):
    if (folder/'.run.lock').exists():raise ValueError('stop the writer before offline reparsing')
    manifest=json.loads((folder/'manifest.json').read_text(encoding='utf-8'));models={m['id']:m for m in manifest['identity']['config']['models']}
    events=[json.loads(l) for l in (folder/'events.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
    latest={(e['model_id'],e['record_id']):e for e in events};recovered=[];ambiguous=[]
    for key,event in latest.items():
        if event['status']=='success' or event.get('http_status')!=200 or event.get('error_type') not in ('invalid_response','ResponseDeadline'):continue
        try:
            response=json.loads((folder/event['response_file']).read_text(encoding='utf-8'))
            answer,text=api.extract(response,models[key[0]].get('api','chat_completions'))
        except (ValueError,KeyError,IndexError,TypeError):ambiguous.append(event['record_id']);continue
        e=dict(event,event_type='offline_reparse',status='success',timestamp=datetime.now(timezone.utc).isoformat(),
            source_attempt=event['attempt'],ocr_raw=text,response_text=answer,extraction_policy=api.decode_transcription(answer)[1],
            usage=response.get('usage'),model_returned=response.get('model'),response_id=response.get('id'))
        e.pop('error',None);e.pop('error_type',None);recovered.append(e)
    with (folder/'events.jsonl').open('a',encoding='utf-8') as f:
        for e in recovered:f.write(json.dumps(e,ensure_ascii=False)+'\n')
    report=dict(timestamp=datetime.now(timezone.utc).isoformat(),recovered=len(recovered),total_offline_recoveries=sum(e.get('event_type')=='offline_reparse' for e in events)+len(recovered),still_ambiguous_or_invalid=ambiguous,network_calls=0,policy='unique JSON text, or explicit final-answer JSON; conflicting candidates without explicit final answer remain failed')
    with (folder/'offline-reparse-history.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(report,ensure_ascii=False)+'\n')
    api.dump(folder/'offline-reparse.json',report);return report


def prepare_resume(folder,source,config):
    if (folder/'.run.lock').exists():raise ValueError('writer still active')
    path=folder/'manifest.json';manifest=json.loads(path.read_text(encoding='utf-8'));old=manifest['identity']
    _,new=api.prepare(source,api.load_config(config),0,42)
    a=dict(old);b=dict(new);a.pop('client_code_sha256');b.pop('client_code_sha256')
    if a!=b:raise ValueError('source/config/images/prompt/postprocessing changed; cannot migrate client')
    models={m['id']:m for m in old['config']['models']};samples={s['record_id']:s for s in old['selection']};checked=0
    for line in (folder/'events.jsonl').read_text(encoding='utf-8').splitlines():
        e=json.loads(line);url,body=api.payload(models[e['model_id']],Path(samples[e['record_id']]['image']))
        if api.digest(json.dumps(body,ensure_ascii=False).encode('utf-8'))!=e['request_sha256']:raise ValueError('request bytes changed')
        checked+=1
    manifest.setdefault('client_migrations',[]).append(dict(timestamp=datetime.now(timezone.utc).isoformat(),
        old_client_sha256=old['client_code_sha256'],new_client_sha256=new['client_code_sha256'],verified_request_hashes=checked,
        reason='offline response parser and evaluation-only CER updates; all saved request bytes reproduced exactly'))
    manifest['identity']=new;api.dump(path,manifest);return checked


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run-dir',type=Path,required=True);p.add_argument('--prepare-resume',action='store_true');p.add_argument('--csv',type=Path);p.add_argument('--config',type=Path)
    args=p.parse_args();folder=args.run_dir.absolute();print(json.dumps(reparse(folder),ensure_ascii=False))
    if args.prepare_resume:
        if not args.csv or not args.config:p.error('--prepare-resume requires --csv and --config')
        print('request hashes checked',prepare_resume(folder,args.csv.absolute(),args.config.absolute()))
    api.evaluate_run(folder)
