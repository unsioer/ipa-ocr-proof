"""Refresh only derived postprocessing after a rule edit; preserve source/reviews."""
import hashlib
import json
import tempfile
from pathlib import Path

from postprocess_ipa import ROOT, PIPELINE, attach, write_report
from proof_file_io import replace_proof_file


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def source_digest(records):
    return sha(''.join(json.dumps([r['record_id'],r['base_value'],r['base_fingerprint']],ensure_ascii=False)+'\n' for r in records).encode('utf-8'))


def main():
    corpus=ROOT/'data/proof/corpus.jsonl'; manifest_path=ROOT/'data/proof/manifest.json'
    original=corpus.read_bytes(); manifest_raw=manifest_path.read_bytes()
    manifest=json.loads(manifest_raw); working=ROOT/manifest['manual_working_csv']
    assert sha(working.read_bytes())==manifest['manual_sha256'], '人工CSV已变，请运行build_proof_corpus.py导入最新来源'
    records=[json.loads(l) for l in original.decode('utf-8').splitlines() if l.strip()]
    assert len(records)==manifest['records']
    before=source_digest(records)
    attach(records)
    assert source_digest(records)==before
    manifest['postprocessing']=write_report(records)
    payload=json.dumps(dict(manifest=manifest,records=records),ensure_ascii=False,separators=(',',':')).replace('\u2028','\\u2028').replace('\u2029','\\u2029')
    (ROOT/'tmp').mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=ROOT/'tmp',prefix='postprocess-') as temp:
        folder=Path(temp)
        outputs={corpus:''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in records),
                 manifest_path:json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',
                 ROOT/'proof/corpus.js':'window.PROOF_DATA = '+payload+';\n'}
        pending=[]
        for i,(target,text) in enumerate(outputs.items()):
            path=folder/f'{i}.tmp';path.write_text(text,encoding='utf-8');pending.append((path,target))
        assert corpus.read_bytes()==original and manifest_path.read_bytes()==manifest_raw, '语料正在被另一流程更新，停止覆盖'
        assert sha(working.read_bytes())==manifest['manual_sha256'], '人工CSV在刷新期间改变，停止覆盖'
        for path,target in pending:replace_proof_file(path,target)
    audit=dict(source_values_and_fingerprints_unchanged=True,source_value_fingerprint_sha256=before,
               manual_working_csv_unchanged=True,manual_sha256=manifest['manual_sha256'],
               human_reviews_and_ocr_sources='never read as normalization inputs or written; existing web reviews retain priority')
    (ROOT/'data/postprocessing'/PIPELINE/'application-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(manifest['postprocessing'],ensure_ascii=False))


if __name__=='__main__':main()
