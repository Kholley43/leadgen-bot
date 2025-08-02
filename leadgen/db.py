"""SQLite helpers for storing and retrieving leads."""

import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Iterable, Optional

DB_PATH = Path(__file__).with_name("leads.db")

CREATE_SQL = """
CREATE TABLE IF NOT EXISTS leads (
    id INTEGER PRIMARY KEY,
    source TEXT,
    author TEXT,
    url TEXT UNIQUE,
    title TEXT,
    snippet TEXT,
    created_at DATETIME,
    status TEXT DEFAULT 'new',
    last_contacted DATETIME
);

CREATE TABLE IF NOT EXISTS outreach (
    id INTEGER PRIMARY KEY,
    lead_id INTEGER REFERENCES leads(id),
    channel TEXT,
    message TEXT,
    sent_at DATETIME
);
"""


def connect():
    """Return a sqlite3 connection (row factory = dict)."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # type: ignore[attr-defined]
    return conn


def init_db() -> None:
    with connect() as conn:
        conn.executescript(CREATE_SQL)
        conn.commit()


def save_lead(**kwargs: Any) -> bool:
    """Insert a lead if URL not already present.

    Returns True if a new row was inserted, False if duplicate.
    Expected kwargs keys: source, author, url, title, snippet, created_at.
    """
    required = {"source", "author", "url", "title", "snippet", "created_at"}
    if not required.issubset(kwargs):
        missing = required - set(kwargs)
        raise ValueError(f"Missing lead fields: {missing}")

    init_db()  # Ensure tables exist
    sql = (
        "INSERT OR IGNORE INTO leads (source, author, url, title, snippet, created_at) "
        "VALUES (:source, :author, :url, :title, :snippet, :created_at)"
    )
    with closing(connect()) as conn:
        cur = conn.execute(sql, kwargs)
        conn.commit()
        return cur.rowcount == 1


if __name__ == "__main__":
    init_db()
    print("Database initialized at", DB_PATH)
