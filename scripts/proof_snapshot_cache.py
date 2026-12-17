"""Versioned on-disk snapshot for the production proofreading service."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import threading
import weakref


HEADER_SIZE = 512


def digest(stream):
    result = hashlib.sha256()
    for chunk in iter(lambda: stream.read(1024 * 1024), b''):
        result.update(chunk)
    return result.digest()


def source_version(corpus, ai):
    with corpus.open('rb') as stream:
        first = digest(stream)
    try:
        with ai.open('rb') as stream:
            second = digest(stream)
    except FileNotFoundError:
        second = hashlib.sha256(b'').digest()
    return hashlib.sha256(first + second).hexdigest()


def builder_inputs(root):
    paths = [root / 'scripts' / name for name in
             ('proof_snapshot_cache.py', 'serve_proof.py', 'proof_ai_revisions.py',
              'postprocess_ipa.py', 'parse_phonology.py')]
    data = root / 'data'
    paths.extend((data / 'phonology_rules.json', data / 'excel_csv/音系.csv'))
    return paths


def builder_version():
    paths = builder_inputs(Path(__file__).resolve().parents[1])
    return hashlib.sha256(b''.join(hashlib.sha256(p.read_bytes()).digest() for p in paths)).hexdigest()


def build(corpus, ai, target):
    from serve_proof import CorpusSnapshot
    snapshot = CorpusSnapshot(corpus, ai)
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as out:
            temp = Path(out.name)
            out.write(bytes(HEADER_SIZE))
            snapshot.file.seek(0)
            shutil.copyfileobj(snapshot.file, out)
            index = out.tell()
            for row in snapshot.records:
                entry = [row, snapshot.offsets[row['record_id']]]
                out.write(json.dumps(entry, ensure_ascii=False, separators=(',', ':')).encode() + b'\n')
        with temp.open('r+b') as out:
            out.seek(HEADER_SIZE)
            header = [snapshot.version, builder_version(), index, snapshot.ai_revision_count,
                      len(snapshot.records), digest(out).hex()]
            out.seek(0)
            out.write(json.dumps(header).encode().ljust(HEADER_SIZE))
            out.flush()
            os.fsync(out.fileno())
        os.replace(temp, target)
    finally:
        snapshot.close()
        if temp is not None:
            temp.unlink(missing_ok=True)


def open_snapshot(corpus, ai, directory, base, pinned=None):
    directory = Path(directory)
    target = directory / 'corpus.snapshot'
    version, builder = pinned or (source_version(corpus, ai), builder_version())

    # Separate JSON lines do not share their decoded field-name strings.
    fields = {name: name for name in (*base.INDEX_FIELDS, 'issues', 'ai_revision')}

    def load(path):
        file = path.open('rb')
        try:
            stored, schema, index, changes, count, checksum = json.loads(file.read(HEADER_SIZE))
            if (stored, schema) != (version, builder) or digest(file).hex() != checksum:
                raise ValueError('snapshot version or checksum mismatch')
            result = object.__new__(base)
            result.records, result.offsets = [], {}
            result.version, result.ai_revision_count = stored, changes
            result.builder_version = schema
            result.file, result.lock = file, threading.Lock()
            result.close = weakref.finalize(result, file.close)
            pool = {}
            page_numbers = {}
            file.seek(index)
            for line in file:
                values, (offset, length) = json.loads(line)
                for key in ('headword_raw', 'book_entry_id', 'dialect_id', 'dialect_name',
                            'base_provenance', 'record_type', 'dialect_association_status',
                            'text_status', 'diacritic_status', 'tone_status',
                            'base_value', 'postprocessed_value'):
                    value = values.get(key)
                    if isinstance(value, str):
                        values[key] = pool.setdefault(value, value)
                for key in ('pdf_page', 'printed_page'):
                    number = values.get(key)
                    if type(number) is int:
                        values[key] = page_numbers.setdefault(number, number)
                row = {fields[name]: value for name, value in values.items()}
                result.records.append(row)
                result.offsets[row['record_id']] = (HEADER_SIZE + offset, length)
            if len(result.records) != count:
                raise ValueError('incomplete snapshot index')
            return result
        except BaseException:
            file.close()
            raise

    try:
        return load(target)
    except (FileNotFoundError, ValueError):
        if pinned:
            raise
        directory.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=directory) as temp:
            candidate = Path(temp) / f'{version}-{builder}.snapshot'
            subprocess.run([sys.executable, __file__, str(corpus), str(ai), str(candidate)], check=True)
            result = load(candidate)
            try:
                manifest = corpus.with_name('manifest.json')
                if manifest.exists():
                    count = json.loads(manifest.read_text(encoding='utf-8')).get('records', len(result.records))
                    if count != len(result.records):
                        raise ValueError('候选快照格数与清单不一致')
                if (source_version(corpus, ai), builder_version()) != (version, builder):
                    raise ValueError('生成快照期间输入已变动')
                # Windows cannot replace an open file. Production uses POSIX.
                if os.name == 'nt':
                    result.close()
                os.replace(candidate, target)
                return load(target) if os.name == 'nt' else result
            except BaseException:
                result.close()
                raise


if __name__ == '__main__':
    if sys.argv[1] == '--prepare':
        from serve_proof import CorpusSnapshot
        corpus, ai, directory = map(Path, sys.argv[2:])
        snapshot = open_snapshot(corpus, ai, directory, CorpusSnapshot)
        manifest_path = corpus.with_name('manifest.json')
        manifest = json.loads(manifest_path.read_text(encoding='utf-8')) if manifest_path.exists() else {}
        if manifest.get('records', len(snapshot.records)) != len(snapshot.records):
            raise ValueError('候选快照格数与清单不一致')
        print(json.dumps(dict(key=[snapshot.version, snapshot.builder_version], manifest=manifest),
                         ensure_ascii=False))
    else:
        build(*map(Path, sys.argv[1:]))
