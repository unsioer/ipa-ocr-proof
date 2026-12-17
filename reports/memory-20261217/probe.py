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

def request(route):
    digest = hashlib.sha256()
    class Sink:
        def write(self, data):
            digest.update(data)
            return len(data)
    h = object.__new__(handler)
    h.wfile = Sink()
    def status(code,*a,**kw):
        assert code == 200, code
    h.start_response = status
    h.get_route(urlsplit('/api/'+route), {'id':'memory-benchmark'})
    return digest.hexdigest()

def run(route):
    start = time.monotonic()
    with ThreadPoolExecutor(1) as pool:
        print(route, pool.submit(request,route).result())
    mark('finished',start)

if 'profile' in sys.argv:
    with store.database.connect() as c:
        rows = c.execute('SELECT payload,user_id FROM review_events WHERE seq IN '
                         '(SELECT max(seq) FROM review_events WHERE shared=1 GROUP BY record_id)')
        mark('buffered')
        latest = {e['record_id']:e for e in map(store.database.attributed_event,rows)}
        mark('decoded-'+str(len(latest)))
        del rows
        mark('released-cursor')
        del latest
    gc.collect()
    mark('released-all')
elif 'parallel' in sys.argv:
    with ThreadPoolExecutor(4) as pool:
        for i in range(3):
            results = list(pool.map(request, ['words']*4))
            assert len(set(results)) == 1
            print(results[0])
            mark('round-'+str(i+1))
    time.sleep(2)
    mark('idle')
elif 'reload' in sys.argv:
    second = load()
    mark('two-indexes')
    del handler, store
    gc.collect()
    mark('after-reload')
else:
    for route in sys.argv[1:] or ['bootstrap','words','words?filter=pending','words?filter=confirmed',
                                  'export?format=history','export?format=wide','ocr-export?format=jsonl']:
        run(route)
    time.sleep(2)
    mark('idle')
print('maxrss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
