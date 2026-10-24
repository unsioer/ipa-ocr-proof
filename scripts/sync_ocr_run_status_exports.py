"""Rebuild existing derived status CSVs from canonical pages after workers stop."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).absolute().parents[1]


def value(v):
    if isinstance(v, (list, dict)):
        return json.dumps(v, ensure_ascii=False)
    return '' if v is None else str(v)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--run', required=True, choices=['body378-808'])
    args = ap.parse_args()
    run = ROOT / 'data/ocr/runs' / args.run
    queue = json.loads((run / 'queue.json').read_text(encoding='utf-8'))
    assert all(c['state'] == 'validated' for c in queue['chunks']), 'Wait for complete delivery'
    changes = []
    checked = 0
    for chunk in queue['chunks']:
        canonical = []
        for n in range(chunk['pdf_first'], chunk['pdf_last'] + 1):
            path = ROOT / f'data/ocr/pages/p{n:04}/cells.jsonl'
            canonical.extend(json.loads(s) for s in path.read_text(encoding='utf-8').splitlines() if s.strip())
        path = ROOT / f"data/ocr/exports/batch-{chunk['batch']}-status.csv"
        before = path.read_bytes()
        with path.open(encoding='utf-8-sig', newline='') as f:
            reader = csv.DictReader(f)
            fields = reader.fieldnames
            old = list(reader)
        expected = [{k: value(r.get(k)) for k in fields} for r in canonical]
        assert len(old) == len(expected)
        assert {r['record_id'] for r in old} == {r['record_id'] for r in expected}
        old_by_id = {r['record_id']: r for r in old}
        different = [r['record_id'] for r in expected if old_by_id[r['record_id']] != r]
        if old != expected or not before.startswith(b'\xef\xbb\xbf'):
            with path.open('w', encoding='utf-8-sig', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=fields)
                writer.writeheader()
                writer.writerows(expected)
            changes.append(dict(batch=chunk['batch'], records=different,
                                old_sha256=hashlib.sha256(before).hexdigest(),
                                new_sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
        with path.open(encoding='utf-8-sig', newline='') as f:
            assert list(csv.DictReader(f)) == expected
        assert path.read_bytes().startswith(b'\xef\xbb\xbf')
        checked += len(expected)
    result = dict(checked_records=checked, checked_batches=len(queue['chunks']), changed_batches=changes,
                  basis='Canonical per-page cells; separate pipeline status overrides are not written back',
                  source_files_modified=False)
    (run / 'status-export-sync.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(dict(checked_records=checked, changed_batches=len(changes))))


if __name__ == '__main__':
    main()
