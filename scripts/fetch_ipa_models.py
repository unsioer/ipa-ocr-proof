"""Fetch public Calamari weights, keeping upstream URLs and byte hashes."""
import hashlib
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).absolute().parents[1]
OUT = ROOT / 'data/local_ocr_models'


def fetch(url):
    return urllib.request.urlopen(url, timeout=90).read()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    if (OUT/'sources.json').exists():
        manifest=json.loads((OUT/'sources.json').read_text(encoding='utf-8'))
        for r in manifest['files']:
            if hashlib.sha256((OUT/r['file']).read_bytes()).hexdigest()!=r['sha256']:
                raise ValueError('existing model bytes changed; preserve and investigate')
        print('Existing pinned downloads verified; no overwrite')
        return
    commit = json.loads(fetch('https://api.github.com/repos/TUM-NLP/ocr-ipa/commits/main'))['sha']
    records = []

    def tree(remote, local):
        for item in json.loads(fetch(f'https://api.github.com/repos/TUM-NLP/ocr-ipa/contents/{remote}?ref={commit}')):
            dest = local / item['name']
            if item['type'] == 'dir':
                tree(item['path'], dest)
            elif item['name'] == 'best.ckpt.json' or 'best.ckpt/' in item['path']:
                dest.parent.mkdir(parents=True, exist_ok=True)
                raw = fetch(item['download_url'])
                dest.write_bytes(raw)
                records.append(dict(file=str(dest.relative_to(OUT)), url=item['download_url'], sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw)))

    tree('model/calamari', OUT / 'ocr-ipa')
    url = 'https://github.com/Calamari-OCR/calamari_models/releases/download/2.2/idiotikon.tar.gz'
    raw = fetch(url)
    (OUT / 'idiotikon.tar.gz').write_bytes(raw)
    records.append(dict(file='idiotikon.tar.gz', url=url, sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw)))
    (OUT / 'sources.json').write_text(json.dumps(dict(ocr_ipa_commit=commit, files=records), ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(dict(commit=commit, downloaded_files=len(records), bytes=sum(r['bytes'] for r in records))))


if __name__ == '__main__':
    main()
