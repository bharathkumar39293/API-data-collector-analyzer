import sqlite3
from typing import Iterable


def create_connection(db_path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            body TEXT NOT NULL
        )
        """
    )
    conn.commit()


def insert_posts(conn: sqlite3.Connection, posts: Iterable[dict]) -> None:
    conn.executemany(
        """
        INSERT OR REPLACE INTO posts (id, user_id, title, body)
        VALUES (:id, :user_id, :title, :body)
        """,
        posts,
    )
    conn.commit()


def fetch_all_posts(conn: sqlite3.Connection) -> list[dict]:
    rows = conn.execute(
        "SELECT id, user_id, title, body FROM posts ORDER BY id"
    ).fetchall()
    return [dict(row) for row in rows]

