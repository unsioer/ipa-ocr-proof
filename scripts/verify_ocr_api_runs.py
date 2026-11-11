"""Offline provenance audit for completed OCR API runs (no network requests)."""
import argparse
import json
from pathlib import Path
import benchmark_ocr_api as api


def verify(folders,source,output):
    source_rows=api.read_rows(source);source_hash=api.digest(source.read_bytes());checks=[];image_hashes={}
    for folder in folders:
        manifest=json.loads((folder/'manifest.json').read_text(encoding='utf-8'));identity=manifest['identity']
        if identity['source_sha256']!=source_hash:raise ValueError('source CSV fingerprint differs')
        if api.read_rows(folder/'reference.csv')!=source_rows:raise ValueError('frozen reference differs')
        if manifest['reference_export_sha256']!=api.digest((folder/'reference.csv').read_bytes()):raise ValueError('frozen reference file changed')
        models={m['id']:m for m in identity['config']['models']};samples={s['record_id']:s for s in identity['selection']};latest={};files={};requests=0;decoded=0
        for sample in samples.values():
            path=Path(sample['image'])
            image_hashes.setdefault(str(path),api.digest(path.read_bytes()))
            if image_hashes[str(path)]!=sample['image_sha256']:raise ValueError('source image changed')
        for line in (folder/'events.jsonl').read_text(encoding='utf-8').splitlines():
            if not line.strip():continue
            e=json.loads(line);key=e['model_id'],e['record_id'];latest[key]=e
            _,body=api.payload(models[key[0]],Path(samples[key[1]]['image']))
            if api.digest(json.dumps(body,ensure_ascii=False).encode('utf-8'))!=e['request_sha256']:raise ValueError('request replay differs')
            requests+=1;response=folder/e['response_file'];raw=response.read_bytes();files[e['response_file']]=api.digest(raw)
            if e['status']=='success':
                _,value=api.extract(json.loads(raw),models[key[0]].get('api','chat_completions'))
                if value!=e['ocr_raw']:raise ValueError('saved prediction differs from saved response')
                decoded+=1
        model_counts={mid:dict(attempted_cells=sum((mid,rid) in latest for rid in samples),success_cells=sum(latest.get((mid,rid),{}).get('status')=='success' for rid in samples)) for mid in models}
        checks.append(dict(run=str(folder),selected_cells=len(samples),models=model_counts,verified_request_hashes=requests,verified_success_responses=decoded,response_file_hashes=files))
    result=dict(source_csv=str(source),source_sha256=source_hash,source_rows=len(source_rows),unique_images_verified=len(image_hashes),network_requests=0,runs=checks)
    output.parent.mkdir(parents=True,exist_ok=True);api.dump(output,result)
    return dict(source_rows=len(source_rows),unique_images=len(image_hashes),runs=len(checks),request_hash_checks=sum(r['verified_request_hashes'] for r in checks),success_response_checks=sum(r['verified_success_responses'] for r in checks))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('runs',type=Path,nargs='+');p.add_argument('--csv',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();print(json.dumps(verify([f.absolute() for f in a.runs],a.csv.absolute(),a.output.absolute()),ensure_ascii=False))
