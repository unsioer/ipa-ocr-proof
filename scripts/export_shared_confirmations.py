"""Write deterministic, shared confirmation history for Git version control."""
import argparse
import filecmp
import json
import sqlite3
import tempfile
from pathlib import Path

from proof_accounts import DEFAULT_DATABASE, Database, add_database_argument
from proof_file_io import replace_proof_file


FIELDS = (
    'record_id', 'revision', 'previous_shared_revision', 'base_fingerprint',
    'corpus_version', 'action', 'value', 'note', 'reviewer', 'timestamp',
    'reviewed_by', 'confirmation_scope', 'manual_uncertainty',
    'text_status', 'diacritic_status', 'tone_status',
)


def shared_confirmation_lines(connection):
    for event in Database.shared_confirmations(connection):
        row = {field: event[field] for field in FIELDS if field in event}
        yield json.dumps(row, ensure_ascii=False, separators=(',', ':')) + '\n'


def export_shared_confirmations(database_path, output):
    database = Database(database_path)
    output = Path(output).resolve()
    legacy = DEFAULT_DATABASE.with_name('reviews.jsonl')
    protected = {legacy.resolve()}
    if database.path is not None:
        protected.add(database.path)
        protected.update(database.path.with_name(database.path.name + suffix) for suffix in ('-wal', '-shm', '-journal'))
    if output in protected or (output.exists() and any(path.exists() and output.samefile(path) for path in protected)):
        raise ValueError('导出路径必须与协作数据库和历史日志分开。')

    output.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with tempfile.TemporaryDirectory(dir=output.parent, prefix='.shared-reviews-') as folder:
        staged = Path(folder) / 'confirmations.jsonl'
        with staged.open('w', encoding='utf-8', newline='\n') as target:
            with database.connect(read_only=True) as connection:
                for line in shared_confirmation_lines(connection):
                    target.write(line)
                    count += 1
        if output.exists() and filecmp.cmp(staged, output, shallow=False):
            return count, False
        replace_proof_file(staged, output)
    return count, True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    add_database_argument(parser)
    parser.add_argument('--output', type=Path, required=True, help='共享确认历史 JSONL 路径')
    args = parser.parse_args()
    try:
        count, changed = export_shared_confirmations(args.database, args.output)
    except (OSError, ValueError, sqlite3.Error) as error:
        parser.exit(1, f'{error}\n')
    print(json.dumps({'confirmations': count, 'changed': changed}))


if __name__ == '__main__':
    main()
