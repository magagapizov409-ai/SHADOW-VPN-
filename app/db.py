import sqlite3

def connect(path):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    return conn

def init_db(path):
    with connect(path) as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            telegram_id INTEGER PRIMARY KEY,
            username TEXT,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS subscriptions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            owner_telegram_id INTEGER NOT NULL REFERENCES users(telegram_id),
            plan_code TEXT NOT NULL,
            status TEXT NOT NULL CHECK(status IN ('pending','active','expired','cancelled')),
            starts_at TEXT,
            expires_at TEXT,
            created_at TEXT NOT NULL,
            payment_reference TEXT UNIQUE
        );
        CREATE TABLE IF NOT EXISTS extra_members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subscription_id INTEGER NOT NULL REFERENCES subscriptions(id) ON DELETE CASCADE,
            member_label TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_sub_owner ON subscriptions(owner_telegram_id);
        CREATE INDEX IF NOT EXISTS idx_sub_expiry ON subscriptions(expires_at);
        """)

def upsert_user(path, telegram_id, username):
    from datetime import datetime, timezone
    now = datetime.now(timezone.utc).isoformat()
    with connect(path) as conn:
        conn.execute("""
            INSERT INTO users(telegram_id, username, created_at) VALUES (?, ?, ?)
            ON CONFLICT(telegram_id) DO UPDATE SET username=excluded.username
        """, (telegram_id, username, now))

def latest_subscription(path, telegram_id):
    with connect(path) as conn:
        return conn.execute("""
            SELECT * FROM subscriptions WHERE owner_telegram_id=?
            ORDER BY id DESC LIMIT 1
        """, (telegram_id,)).fetchone()
