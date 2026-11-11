"""Offline byte/coverage audit for local IPA benchmark, not linguistic review."""
import json
from pathlib import Path
from benchmark_ocr_api import digest, dump, read_rows

ROOT=Path(__file__).absolute().parents[1]
run=ROOT/'data/local_ocr_benchmarks/calamari-20261109'
report=ROOT/'reports/local-ipa-benchmark-20261109'
manifest=json.loads((run/'manifest.json').read_text(encoding='utf-8'))
assert digest((run/'reference.csv').read_bytes())==manifest['reference_sha256']
for name,expected in manifest['weight_sha256'].items():
    assert digest((ROOT/'data/local_ocr_models'/name).read_bytes())==expected,name
ids={s['record_id'] for s in manifest['selection']}
outputs=[]
for path in sorted(run.glob('*.jsonl')):
    if path.name.startswith(('controls','smoke')):continue
    predictions=[json.loads(s) for s in path.read_text(encoding='utf-8').splitlines() if s.strip()]
    assert len(predictions)==len(ids) and {r['record_id'] for r in predictions}==ids,path
    assert all(isinstance(r['ocr_raw'],str) for r in predictions)
    outputs.append(dict(file=str(path.relative_to(ROOT)),rows=len(predictions),sha256=digest(path.read_bytes())))
images=0
for variant in ['', 'interior-', 'grid-', 'grid-long-', 'binary-']:
    selection=json.loads((run/(variant+'selection.json')).read_text(encoding='utf-8'))
    assert {s['record_id'] for s in selection}==ids
    for s in selection:
        assert digest(Path(s['image']).read_bytes())==s['image_sha256']
        images+=1
old=read_rows(ROOT/'reports/api-benchmark-20261109/模型识别结果.csv')
new=read_rows(ROOT/'reports/api-benchmark-20261109-v10-final/模型识别结果.csv')
assert [(r['model_id'],r['record_id'],r['ocr_raw'],r['human_reference'],r['status']) for r in old]==[(r['model_id'],r['record_id'],r['ocr_raw'],r['human_reference'],r['status']) for r in new]
report.mkdir(exist_ok=True)
dump(report/'provenance-audit.json',dict(status='passed',reference_sha256=manifest['reference_sha256'],weight_files=len(manifest['weight_sha256']),checked_original_and_derived_images=images,outputs=outputs,local_predictions=sum(x['rows'] for x in outputs),api_raw_human_status_unchanged_rows=len(old),scope='byte hashes and coverage only; not IPA or crop-boundary certification'))
print('Audit passed:',len(outputs),'outputs;',images,'images;',len(old),'API raw/reference rows unchanged')
