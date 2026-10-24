# -*- coding: utf-8 -*-
import json,multiprocessing,sys
from pathlib import Path
ROOT=Path('.').absolute();TEST=ROOT/'tmp/body_queue_lock_test'
def worker(lane):
    sys.path.insert(0,str(ROOT/'scripts'))
    import track_body021_376 as t
    t.RUN=TEST
    sys.argv=['track','--claim-next',lane,'--chunks','1','--claim-only']
    t.main()
if __name__=='__main__':
    TEST.mkdir(parents=True,exist_ok=True)
    chunks=[dict(batch=f'T{i}',body_first=i,body_last=i,owner=None,state='queued') for i in range(3)]
    (TEST/'queue.json').write_text(json.dumps({'chunks':chunks}),encoding='utf-8')
    jobs=[multiprocessing.Process(target=worker,args=(lane,)) for lane in ['A','B','C']]
    for p in jobs:p.start()
    for p in jobs:p.join(20);assert p.exitcode==0
    result=json.loads((TEST/'queue.json').read_text(encoding='utf-8'))
    assert {c['owner'] for c in result['chunks']}=={'A','B','C'}
    assert len({c['batch'] for c in result['chunks']})==3
    assert not (TEST/'queue.lock').exists()
    print('PASS: three simultaneous claims assigned three disjoint batches; no production queue writes')
