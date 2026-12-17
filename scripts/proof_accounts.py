"""Persistence and operator commands for the collaborative proof service."""
import argparse
import getpass
import hashlib
import hmac
import json
import re
import runpy
import secrets
import sqlite3
import time
from contextlib import contextmanager
from itertools import islice
from pathlib import Path


DEFAULT_DATABASE = Path(__file__).resolve().parents[1] / 'data/proof/collaboration.sqlite3'
PASSWORD_ROUNDS = 600_000
SESSION_SECONDS = 12 * 60 * 60
LEGACY_AUTHOR = 'Jianheng'

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id TEXT PRIMARY KEY, name TEXT NOT NULL, salt BLOB, verifier BLOB,
    active INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS account_access (user_id TEXT PRIMARY KEY REFERENCES users(id), level TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS sessions (
    token_hash BLOB PRIMARY KEY, user_id TEXT NOT NULL REFERENCES users(id),
    expires INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS sessions_user ON sessions(user_id);
CREATE TABLE IF NOT EXISTS review_events (
    seq INTEGER PRIMARY KEY,
    revision TEXT NOT NULL UNIQUE,
    record_id TEXT NOT NULL,
    user_id TEXT NOT NULL REFERENCES users(id),
    shared INTEGER NOT NULL,
    payload TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS shared_by_record ON review_events(record_id, seq) WHERE shared=1;
CREATE INDEX IF NOT EXISTS events_by_author ON review_events(user_id, record_id, seq);
CREATE TABLE IF NOT EXISTS drafts (
    user_id TEXT NOT NULL REFERENCES users(id), record_id TEXT NOT NULL,
    revision TEXT NOT NULL REFERENCES review_events(revision),
    PRIMARY KEY(user_id, record_id)
);
CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT NOT NULL);
"""

TRANSFER_FIELDS = {
    'users': ('id', 'name', 'salt', 'verifier', 'active'),
    'account_access': ('user_id', 'level'),
    'sessions': ('token_hash', 'user_id', 'expires'),
    'review_events': ('seq', 'revision', 'record_id', 'user_id', 'shared', 'payload'),
    'drafts': ('user_id', 'record_id', 'revision'),
    'settings': ('key', 'value'),
}


def is_mysql_database(database):
    return str(database).startswith('mysql:')


def transfer_rows(source, target):
    for table in TRANSFER_FIELDS:
        if target.execute(f'SELECT 1 FROM {table} LIMIT 1').fetchone():
            raise ValueError('目标数据库已有数据，停止复制。')
    counts = {}
    for table, fields in TRANSFER_FIELDS.items():
        if table == 'account_access' and isinstance(source, sqlite3.Connection):
            if not source.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='account_access'").fetchone():
                counts[table] = 0
                continue
        columns = ', '.join(f'`{field}`' for field in fields)
        parameters = ', '.join('?' for _ in fields)
        rows = iter(source.execute(f'SELECT {columns} FROM {table} ORDER BY `{fields[0]}`'))
        count = 0
        while batch := list(islice(rows, 256)):
            target.executemany(f'INSERT INTO {table} ({columns}) VALUES ({parameters})',
                               [tuple(row[field] for field in fields) for row in batch])
            count += len(batch)
        counts[table] = count
    return counts


def account_id(name):
    if not isinstance(name, str) or not re.fullmatch(r'(?:[a-z0-9_]{1,64}|[A-Za-z0-9][A-Za-z0-9_.-]{0,63})', name):
        raise ValueError('账号须为 1–64 个英文字母、数字、点、下划线或连字符，且以字母或数字开头。')
    return name.lower()


def password_hash(password, salt):
    return hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, PASSWORD_ROUNDS)


def token_hash(token):
    return hashlib.sha256(token.encode('ascii')).digest()


class Database:
    session_seconds = SESSION_SECONDS

    def __init__(self, path, initialize=False):
        self.mysql = None
        if is_mysql_database(path):
            self.path = None
            backend = runpy.run_path(str(Path(__file__).with_name('proof_mysql.py')))['MySQLBackend']
            self.mysql = backend(str(path).removeprefix('mysql:'))
            with self.connect(create=initialize) as connection:
                if initialize:
                    self.mysql.initialize(connection)
                connection.execute('SELECT id FROM users LIMIT 1')
            return
        self.path = Path(path).resolve()
        if initialize:
            self.path.parent.mkdir(parents=True, exist_ok=True)
        elif not self.path.is_file():
            raise ValueError(f'协作数据库不存在，请先运行 proof_accounts.py init：{self.path}')
        with self.connect(create=initialize, read_only=not initialize) as connection:
            if initialize:
                connection.executescript(SCHEMA)
            connection.execute('SELECT id FROM users LIMIT 1')

    @contextmanager
    def connect(self, *, write=False, create=False, read_only=False):
        if self.mysql:
            with self.mysql.connect(write=write, create=create) as connection:
                yield connection
            return
        mode = 'rwc' if create else 'ro' if read_only else 'rw'
        uri = self.path.as_uri() + f'?mode={mode}'
        connection = sqlite3.connect(uri, uri=True, timeout=5, isolation_level=None)
        connection.row_factory = sqlite3.Row
        try:
            connection.execute('PRAGMA foreign_keys=ON')
            if not create:
                connection.execute('BEGIN IMMEDIATE' if write else 'BEGIN')
            yield connection
            connection.commit()
        except BaseException:
            connection.rollback()
            raise
        finally:
            connection.close()

    def set_password(self, name, password, *, create=False):
        user_id = account_id(name)
        if not 8 <= len(password) <= 20:
            raise ValueError('密码须为 8–20 个字符。')
        salt = secrets.token_bytes(16)
        verifier = password_hash(password, salt)
        with self.connect(write=True) as connection:
            user = connection.execute('SELECT salt FROM users WHERE id=?', (user_id,)).fetchone()
            if create:
                if user is None:
                    connection.execute('INSERT INTO users VALUES(?,?,?,?,1)', (user_id, name, salt, verifier))
                elif user['salt'] is not None:
                    raise ValueError('账号已存在。')
                else:
                    connection.execute('UPDATE users SET salt=?, verifier=?, active=1 WHERE id=?',
                                       (salt, verifier, user_id))
            else:
                if user is None or user['salt'] is None:
                    raise ValueError('账号尚未开通。')
                connection.execute('UPDATE users SET salt=?, verifier=? WHERE id=?',
                                   (salt, verifier, user_id))
            connection.execute('DELETE FROM sessions WHERE user_id=?', (user_id,))

    def set_active(self, name, active):
        user_id = account_id(name)
        with self.connect(write=True) as connection:
            updated = connection.execute('UPDATE users SET active=? WHERE id=? AND salt IS NOT NULL',
                                         (active, user_id))
            if not updated.rowcount:
                raise ValueError('账号尚未开通。')
            connection.execute('DELETE FROM sessions WHERE user_id=?', (user_id,))

    def login(self, name, password):
        user_id = account_id(name)
        if not 1 <= len(password) <= 256:
            return None
        with self.connect() as connection:
            user = connection.execute('SELECT * FROM users WHERE id=?', (user_id,)).fetchone()
        salt = user['salt'] if user and user['salt'] else bytes(16)
        computed = password_hash(password, salt)
        if not user or not user['active'] or not hmac.compare_digest(computed, user['verifier']):
            return None
        token = secrets.token_urlsafe(32)
        with self.connect(write=True) as connection:
            now = int(time.time())
            connection.execute('DELETE FROM sessions WHERE expires<=?', (now,))
            cursor = connection.execute(
                'INSERT INTO sessions SELECT ?, id, ? FROM users WHERE id=? AND active=1 AND verifier=?',
                (token_hash(token), now + SESSION_SECONDS, user_id, computed))
            return token if cursor.rowcount else None

    @staticmethod
    def session_user(connection, token):
        if not token or not re.fullmatch(r'[A-Za-z0-9_-]{43}', token):
            return None
        return connection.execute(
            'SELECT users.id, users.name FROM sessions JOIN users ON users.id=sessions.user_id '
            'WHERE token_hash=? AND expires>? AND active=1',
            (token_hash(token), int(time.time()))).fetchone()

    def logout(self, token):
        if token and re.fullmatch(r'[A-Za-z0-9_-]{43}', token):
            with self.connect(write=True) as connection:
                connection.execute('DELETE FROM sessions WHERE token_hash=?', (token_hash(token),))

    @staticmethod
    def attributed_event(row):
        """Resolve missing signatures in a read projection, leaving the stored event intact."""
        event = json.loads(row['payload'])
        if (event.get('reviewer') or '').strip() in ('', '未署名'):
            author_id = row['user_id']
            event['reviewer'] = LEGACY_AUTHOR if author_id == LEGACY_AUTHOR.lower() else author_id
        return event

    @staticmethod
    def iter_current_confirmations(connection, record_ids=None):
        if record_ids is not None and not record_ids:
            return
        scope = '' if record_ids is None else ' AND record_id IN (' + ','.join('?' for _ in record_ids) + ')'
        read = getattr(connection, 'stream', connection.execute)
        # MySQL scans every payload for WHERE seq IN (SELECT MAX(...) GROUP BY ...).
        # Drive small word queries from their grouped IDs and look up rows by primary key.
        if record_ids is not None:
            rows = read('SELECT payload,user_id FROM review_events JOIN '
                        '(SELECT MAX(seq) AS last_seq FROM review_events WHERE shared=1' +
                        scope + ' GROUP BY record_id) AS latest ON seq=last_seq', record_ids)
        else:
            rows = read('SELECT payload,user_id FROM review_events WHERE seq IN '
                        '(SELECT MAX(seq) FROM review_events WHERE shared=1 GROUP BY record_id)')
        yield from map(Database.attributed_event, rows)

    @staticmethod
    def current_confirmations(connection, record_ids=None):
        return {event['record_id']: event for event in Database.iter_current_confirmations(connection, record_ids)}

    @staticmethod
    def shared_confirmations(connection):
        rows = connection.execute('SELECT payload,user_id FROM review_events WHERE shared=1 ORDER BY seq')
        for row in rows:
            yield Database.attributed_event(row)

    @staticmethod
    def add_event(connection, event):
        connection.execute('INSERT INTO review_events(revision,record_id,user_id,shared,payload) VALUES(?,?,?,?,?)',
                           (event['revision'], event['record_id'], event['author_id'],
                            event['action'] == 'confirm', json.dumps(event, ensure_ascii=False)))
        key = event['author_id'], event['record_id']
        connection.execute('DELETE FROM drafts WHERE user_id=? AND record_id=?', key)
        if event['action'] == 'draft':
            connection.execute('INSERT INTO drafts VALUES(?,?,?)', (*key, event['revision']))

    def import_reviews(self, path):
        raw = Path(path).read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        author_id = account_id(LEGACY_AUTHOR)
        count = 0
        shared = {}
        with self.connect(write=True) as connection:
            previous = connection.execute("SELECT value FROM settings WHERE `key`='legacy_import'").fetchone()
            if previous and previous['value'] == digest:
                return 0
            if previous or connection.execute('SELECT 1 FROM review_events LIMIT 1').fetchone():
                raise ValueError('数据库已有修订，只能重复导入完全相同的原始日志。')
            if not connection.execute('SELECT id FROM users WHERE id=?', (author_id,)).fetchone():
                connection.execute('INSERT INTO users(id,name) VALUES(?,?)', (author_id, LEGACY_AUTHOR))
            for line in raw.decode('utf-8-sig').split('\n'):
                if not line.strip():
                    continue
                event = json.loads(line)
                if event['action'] not in ('draft', 'confirm'):
                    raise ValueError('原日志含未知的修订动作。')
                record_id = event['record_id']
                event.update(author_id=author_id,
                             previous_shared_revision=shared.get(record_id))
                self.add_event(connection, event)
                if event['action'] == 'confirm':
                    shared[record_id] = event['revision']
                count += 1
            connection.execute("INSERT INTO settings VALUES('legacy_import',?)", (digest,))
        return count

    def backup(self, path):
        path = Path(path)
        if self.mysql:
            with path.open('xb'):
                pass
            try:
                target = Database(path, initialize=True)
                with self.connect(read_only=True) as source, target.connect(write=True) as destination:
                    transfer_rows(source, destination)
            except BaseException:
                path.unlink()
                raise
            return
        with Path(path).open('xb'):
            pass
        target = sqlite3.connect(path)
        try:
            with self.connect() as source:
                source.backup(target)
        finally:
            target.close()

    def migrate_sqlite(self, path):
        if not self.mysql:
            raise ValueError('迁入目标须是 MySQL 协作库。')
        source = Database(path)
        with source.connect(read_only=True) as origin, self.connect(write=True) as destination:
            if origin.execute('PRAGMA integrity_check').fetchone()[0] != 'ok':
                raise ValueError('SQLite 来源完整性检查失败。')
            return transfer_rows(origin, destination)


def read_review_snapshot(database_path):
    """Return shared confirmations and active draft fingerprints from one read transaction."""
    database = Database(database_path)
    with database.connect(read_only=True) as connection:
        confirmations = database.current_confirmations(connection)
        rows = connection.execute('SELECT payload FROM drafts JOIN review_events USING(revision)')
        drafts = {}
        for row in rows:
            event = json.loads(row['payload'])
            drafts.setdefault(event['record_id'], {})[event['revision']] = event['base_fingerprint']
    return confirmations, drafts


def add_database_argument(parser, *, required=True):
    parser.add_argument('--database', required=required, help='SQLite 文件路径或 mysql:库名')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--database', default=DEFAULT_DATABASE, help='SQLite 文件路径或 mysql:库名')
    commands = parser.add_subparsers(dest='command', required=True)
    for name in ('init', 'list'):
        commands.add_parser(name)
    for name in ('create', 'reset-password', 'disable', 'enable'):
        commands.add_parser(name).add_argument('username')
    commands.add_parser('import-reviews').add_argument('path', type=Path)
    commands.add_parser('migrate-sqlite').add_argument('path', type=Path)
    commands.add_parser('backup').add_argument('path', type=Path)
    args = parser.parse_args()
    try:
        database = Database(args.database, initialize=args.command == 'init')
        if args.command in ('create', 'reset-password'):
            password = getpass.getpass('密码：')
            if password != getpass.getpass('再输入一次：'):
                raise ValueError('两次输入的密码不同。')
            database.set_password(args.username, password, create=args.command == 'create')
        elif args.command in ('disable', 'enable'):
            database.set_active(args.username, args.command == 'enable')
        elif args.command == 'list':
            with database.connect() as connection:
                for user in connection.execute('SELECT id,name,active,salt IS NOT NULL AS opened FROM users ORDER BY id'):
                    status = '启用' if user['active'] else '停用' if user['opened'] else '待开通'
                    print(f"{user['name']}\t{user['id']}\t{status}")
        elif args.command == 'import-reviews':
            print(f'已导入 {database.import_reviews(args.path)} 条修订。')
        elif args.command == 'migrate-sqlite':
            print(json.dumps(database.migrate_sqlite(args.path)))
        elif args.command == 'backup':
            database.backup(args.path)
            print(args.path.resolve())
    except (OSError, ValueError, KeyError, sqlite3.Error) as error:
        parser.exit(1, f'{error}\n')


if __name__ == '__main__':
    main()
