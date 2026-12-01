"""Write deterministic, shared confirmation history for Git version control."""
import argparse
import filecmp
import json
import sqlite3
import tempfile
from pathlib import Path

from proof_accounts import DEFAULT_DATABASE, Database, add_database_argument
from proof_mysql import MySQLBackend
from proof_file_io import replace_proof_file


FIELDS = (
    'record_id', 'revision', 'previous_shared_revision', 'base_fingerprint',
    'corpus_version', 'action', 'value', 'note', 'reviewer', 'timestamp',
    'reviewed_by', 'confirmation_scope', 'manual_uncertainty', 'chinese_loanword',
    'text_status', 'diacritic_status', 'tone_status',
)


def shared_confirmation_lines(connection, *, shared_view=False):
    if shared_view:
        rows = connection.execute('SELECT payload,user_id FROM export_shared_reviews ORDER BY seq')
        events = map(Database.attributed_event, rows)
    else:
        events = Database.shared_confirmations(connection)
    for event in events:
        row = {field: event[field] for field in FIELDS if field in event}
        yield json.dumps(row, ensure_ascii=False, separators=(',', ':')) + '\n'


def export_shared_confirmations(database_path, output, *, shared_view=False):
    if shared_view:
        if not str(database_path).startswith('mysql:'):
            raise ValueError('只读共享视图需要 MySQL。')
        database = MySQLBackend(str(database_path)[6:])
    else:
        database = Database(database_path)
    output = Path(output).resolve()
    legacy = DEFAULT_DATABASE.with_name('reviews.jsonl')
    protected = {legacy.resolve()}
    if not shared_view and database.path is not None:
        protected.add(database.path)
        protected.update(database.path.with_name(database.path.name + suffix) for suffix in ('-wal', '-shm', '-journal'))
    if output in protected or (output.exists() and any(path.exists() and output.samefile(path) for path in protected)):
        raise ValueError('导出路径必须与协作数据库和历史日志分开。')

    output.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with tempfile.TemporaryDirectory(dir=output.parent, prefix='.shared-reviews-') as folder:
        staged = Path(folder) / 'confirmations.jsonl'
        with staged.open('w', encoding='utf-8', newline='\n') as target:
            with (database.connect() if shared_view else database.connect(read_only=True)) as connection:
                for line in shared_confirmation_lines(connection, shared_view=shared_view):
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
    parser.add_argument('--shared-view', action='store_true', help='通过只读 MySQL 视图导出')
    args = parser.parse_args()
    try:
        count, changed = export_shared_confirmations(args.database, args.output, shared_view=args.shared_view)
    except (OSError, ValueError, sqlite3.Error) as error:
        parser.exit(1, f'{error}\n')
    print(json.dumps({'confirmations': count, 'changed': changed}))


if __name__ == '__main__':
    main()
