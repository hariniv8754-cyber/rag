import sqlite3
from pathlib import Path

DB_PATH = Path("student_mentor.db")


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS chat_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                role TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_message(session_id, role, message):
    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO chat_history (session_id, role, message)
            VALUES (?, ?, ?)
            """,
            (session_id, role, message)
        )


def get_messages(session_id):
    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT role, message, created_at
            FROM chat_history
            WHERE session_id = ?
            ORDER BY id
            """,
            (session_id,)
        ).fetchall()

    return [dict(row) for row in rows]