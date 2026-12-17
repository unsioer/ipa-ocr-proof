"""MySQL/InnoDB storage for the proof service over a local Unix socket."""
import os
import re
import sqlite3
from contextlib import contextmanager, suppress


SCHEMA = (
    '''CREATE TABLE IF NOT EXISTS users (
        id VARCHAR(64) PRIMARY KEY, name VARCHAR(64) NOT NULL,
        salt VARBINARY(16), verifier VARBINARY(32),
        active TINYINT NOT NULL DEFAULT 0
    )''',
    '''CREATE TABLE IF NOT EXISTS account_access (
        user_id VARCHAR(64) PRIMARY KEY, level VARCHAR(12) NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )''',
    '''CREATE TABLE IF NOT EXISTS sessions (
        token_hash VARBINARY(32) PRIMARY KEY, user_id VARCHAR(64) NOT NULL,
        expires BIGINT NOT NULL, KEY sessions_user (user_id),
        FOREIGN KEY (user_id) REFERENCES users(id)
    )''',
    '''CREATE TABLE IF NOT EXISTS review_events (
        seq BIGINT AUTO_INCREMENT PRIMARY KEY, revision VARCHAR(191) NOT NULL UNIQUE,
        record_id VARCHAR(191) NOT NULL, user_id VARCHAR(64) NOT NULL,
        shared TINYINT NOT NULL, payload LONGTEXT NOT NULL,
        KEY shared_by_record (shared, record_id, seq),
        KEY events_by_author (user_id, record_id, seq),
        FOREIGN KEY (user_id) REFERENCES users(id)
    )''',
    '''CREATE TABLE IF NOT EXISTS drafts (
        user_id VARCHAR(64) NOT NULL, record_id VARCHAR(191) NOT NULL,
        revision VARCHAR(191) NOT NULL, PRIMARY KEY (user_id, record_id),
        FOREIGN KEY (user_id) REFERENCES users(id),
        FOREIGN KEY (revision) REFERENCES review_events(revision)
    )''',
    '''CREATE TABLE IF NOT EXISTS settings (
        `key` VARCHAR(191) PRIMARY KEY, value LONGTEXT NOT NULL
    )''',
    '''CREATE TABLE IF NOT EXISTS proof_write_lock (id TINYINT PRIMARY KEY)''',
)


class Connection:
    def __init__(self, raw):
        self.raw = raw

    def execute(self, query, params=()):
        cursor = self.raw.cursor()
        cursor.execute(query.replace('?', '%s'), params or None)
        return cursor

    def stream(self, query, params=()):
        """Consume one result before issuing another statement on this connection."""
        from MySQLdb.cursors import SSDictCursor
        with self.raw.cursor(SSDictCursor) as cursor:
            cursor.execute(query.replace('?', '%s'), params or None)
            yield from cursor

    def executemany(self, query, rows):
        with self.raw.cursor() as cursor:
            cursor.executemany(query.replace('?', '%s'), rows)


class MySQLBackend:
    def __init__(self, schema):
        if not re.fullmatch(r'[A-Za-z0-9_]{1,64}', schema):
            raise ValueError('MySQL 协作库名称无效。')
        try:
            import pwd
            import MySQLdb
            from MySQLdb.constants import CLIENT
            from MySQLdb.cursors import DictCursor
        except ImportError as error:
            raise ValueError('MySQL 协作模式需要 Unix socket 和系统 Python MySQLdb 驱动。') from error
        self.driver = MySQLdb
        self.options = dict(user=pwd.getpwuid(os.geteuid()).pw_name,
                            unix_socket=os.environ.get('IPA_PROOF_MYSQL_SOCKET', '/run/mysqld/mysqld.sock'),
                            db=schema, charset='utf8mb4', cursorclass=DictCursor,
                            client_flag=CLIENT.FOUND_ROWS, connect_timeout=5)

    @staticmethod
    def initialize(connection):
        for table in SCHEMA:
            connection.execute(table + ' ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_bin')
        connection.execute('INSERT IGNORE INTO proof_write_lock VALUES (1)')

    @contextmanager
    def connect(self, *, write=False, create=False):
        raw = None
        try:
            raw = self.driver.connect(**self.options)
            connection = Connection(raw)
            if not create:
                if write:
                    connection.execute('SET SESSION innodb_lock_wait_timeout=5')
                connection.execute('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ')
                connection.execute('START TRANSACTION ' + ('READ WRITE' if write else 'READ ONLY'))
                # Serialize review/credential writes across processes, like BEGIN IMMEDIATE in SQLite.
                # Acquire the lock before starting the consistent read snapshot.
                if write and not connection.execute('SELECT id FROM proof_write_lock WHERE id=1 FOR UPDATE').fetchone():
                    raise sqlite3.OperationalError('MySQL 协作库缺少写入锁，请检查数据库初始化。')
            yield connection
            raw.commit()
        except (self.driver.OperationalError, self.driver.InterfaceError) as error:
            raise sqlite3.OperationalError(f'MySQL 协作库操作失败：{error}') from error
        except self.driver.DatabaseError as error:
            raise sqlite3.DatabaseError(f'MySQL 协作库查询失败：{error}') from error
        finally:
            if raw is not None:
                with suppress(self.driver.Error):
                    raw.rollback()
                raw.close()
