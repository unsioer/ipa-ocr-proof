"""Linux isolated read-only benchmark. Run from the copy of the application tree."""
import gc, hashlib, json, os, sys, time, resource
from pathlib import Path
from urllib.parse import urlsplit
from concurrent.futures import ThreadPoolExecutor

root = Path.cwd()
sys.path.insert(0, str(root / 'scripts'))
import serve_proof as app

def mark(stage, start=None):
    s = dict(line.split(':', 1) for line in Path('/proc/self/status').read_text().splitlines() if ':' in line)
    print(stage, *(k+'='+str(round(int(s[k].split()[0])/1024, 2)) for k in ('VmRSS','VmHWM','VmSwap')),
          'seconds='+str(round(time.monotonic()-start,3)) if start else '', flush=True)

def load():
    # Both copies read the same existing immutable file. No cache writes or rebuilds.
    path = Path(os.environ['IPA_PROOF_SNAPSHOT_CACHE'])/'corpus.snapshot'
    with path.open('rb') as f:
        key = json.loads(f.read(512))[:2]
    manifest = json.loads((root/'data/proof/manifest.json').read_text())
    return app.make_handler(root, database_path='mysql:ipa_ocr', base_path='/test',
                            public_origin='https://example.invalid', handoff=dict(key=key, manifest=manifest))

mark('imports')
t = time.monotonic()
handler, store = load()
mark('ready', t)
with store.database.connect() as c:
    print('seq', handler.shared_version(c), 'records',len(store.records))
import io, statistics
from urllib.parse import urlencode
fast=hasattr(handler,'warm_navigation')
if fast:
    t=time.monotonic()
    handler.warm_navigation()
    assert store.navigation is not None
    mark('warm',t)
def request(route):
    h=object.__new__(handler)
    h.wfile=io.BytesIO()
    def status(code,*a,**kw):
        assert code==200,code
    h.start_response=status
    h.get_route(urlsplit('/api/'+route),{'id':'benchmark-no-user'})
    return json.loads(h.wfile.getvalue())

def measure(label,fn,repeats):
    times=[]
    for _ in range(repeats):
        start=time.monotonic()
        result=fn()
        times.append(round(1000*(time.monotonic()-start),2))
    digest=hashlib.sha256(json.dumps(result,sort_keys=True).encode()).hexdigest()
    print('result',label,digest)
    print(label,'ms',times,'median',statistics.median(times))
    return result

rid=next(iter(store.records))
path='words?locate=pending&after='+rid
def navigate():
    data=request(path+('&include_word=1' if fast else ''))
    word=data['selection']['book_entry_id']
    detail=data.pop('selected_word') if fast else request('word?'+urlencode({'word':word}))
    return data,detail

n=7 if fast else 3
measure('bootstrap',lambda:request('bootstrap'),2)
measure('locate',lambda:request(path),n)
combined=measure('navigate',navigate,n)
for label,query in [('pending','filter=pending'),('confirmed','filter=confirmed'),
                    ('jump','jump_page=50'),('search','q=ma'),('dialect','dialect=03'),
                    ('regex','regex=1&q=^ma'),('drafts','filter=drafts')]:
    measure(label,lambda:request('words?'+query),2 if fast else 1)
if fast:
    assert navigate()==combined
    def replay():
        # Replay the real last append by removing its value from a private in-memory
        # copy, retaining unrelated summaries and re-reading the tail in a read-only transaction.
        old=store.navigation
        with store.database.connect() as c:
            last=c.execute('SELECT record_id FROM review_events WHERE seq=?',(old.seq,)).fetchone()['record_id']
        prior=old.latest.copy()
        prior.pop(last,None)
        store.navigation=app.Navigation(old.generation-1,old.seq-1,prior,old,{store.records[last]['book_entry_id']})
        result=navigate()
        assert result==combined
        return result
    measure('replay',replay,5)
    with ThreadPoolExecutor(4) as pool:
        for _ in range(3):
            assert all(v==combined for v in pool.map(lambda _:navigate(),range(4)))
    mark('parallel')
time.sleep(2)
mark('idle')
