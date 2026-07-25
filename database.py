import sqlite3
import os
from datetime import datetime
from contextlib import contextmanager

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "quiz_platform.db")


class QuizDatabase:

    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        self._init_tables()

    @contextmanager
    def _connect(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        try:
            yield conn
            conn.commit()
        finally:
            conn.close()

    def _init_tables(self):
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT UNIQUE NOT NULL,
                    created_at TEXT NOT NULL
                )
            """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS quiz_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    user_name TEXT NOT NULL,
                    category TEXT NOT NULL,
                    difficulty TEXT NOT NULL,
                    score INTEGER NOT NULL,
                    total_questions INTEGER NOT NULL,
                    correct INTEGER NOT NULL,
                    incorrect INTEGER NOT NULL,
                    percentage REAL NOT NULL,
                    time_taken INTEGER NOT NULL,
                    played_at TEXT NOT NULL,
                    FOREIGN KEY (user_id) REFERENCES users (id)
                )
            """)
            conn.commit()

    def get_or_create_user(self, name: str) -> int:
        name = name.strip()
        with self._connect() as conn:
            row = conn.execute("SELECT id FROM users WHERE name = ?", (name,)).fetchone()
            if row:
                return row["id"]
            cur = conn.execute(
                "INSERT INTO users (name, created_at) VALUES (?, ?)",
                (name, datetime.now().isoformat()),
            )
            return cur.lastrowid

    def get_all_users(self):
        with self._connect() as conn:
            rows = conn.execute("""
                SELECT u.id, u.name, u.created_at,
                       COUNT(h.id) as quizzes_taken,
                       COALESCE(AVG(h.percentage), 0) as avg_percentage
                FROM users u
                LEFT JOIN quiz_history h ON u.id = h.user_id
                GROUP BY u.id
                ORDER BY u.created_at DESC
            """).fetchall()
            return [dict(r) for r in rows]

    def delete_user(self, user_id: int):
        with self._connect() as conn:
            conn.execute("DELETE FROM quiz_history WHERE user_id = ?", (user_id,))
            conn.execute("DELETE FROM users WHERE id = ?", (user_id,))

    def save_quiz_result(self, user_id: int, user_name: str, category: str, difficulty: str,
                          score: int, total_questions: int, correct: int, incorrect: int,
                          percentage: float, time_taken: int):
        with self._connect() as conn:
            conn.execute("""
                INSERT INTO quiz_history
                (user_id, user_name, category, difficulty, score, total_questions,
                 correct, incorrect, percentage, time_taken, played_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (user_id, user_name, category, difficulty, score, total_questions,
                  correct, incorrect, percentage, time_taken, datetime.now().isoformat()))

    def get_user_history(self, user_id: int):
        with self._connect() as conn:
            rows = conn.execute("""
                SELECT * FROM quiz_history
                WHERE user_id = ?
                ORDER BY played_at DESC
            """, (user_id,)).fetchall()
            return [dict(r) for r in rows]

    def get_leaderboard(self, category: str = None, limit: int = 20):
        with self._connect() as conn:
            if category and category != "All Categories":
                rows = conn.execute("""
                    SELECT user_name, category, difficulty, score, total_questions,
                           percentage, time_taken, played_at
                    FROM quiz_history
                    WHERE category = ?
                    ORDER BY percentage DESC, score DESC, time_taken ASC
                    LIMIT ?
                """, (category, limit)).fetchall()
            else:
                rows = conn.execute("""
                    SELECT user_name, category, difficulty, score, total_questions,
                           percentage, time_taken, played_at
                    FROM quiz_history
                    ORDER BY percentage DESC, score DESC, time_taken ASC
                    LIMIT ?
                """, (limit,)).fetchall()
            return [dict(r) for r in rows]

    def get_all_history(self):
        with self._connect() as conn:
            rows = conn.execute("SELECT * FROM quiz_history ORDER BY played_at DESC").fetchall()
            return [dict(r) for r in rows]

    def get_stats_summary(self):
        with self._connect() as conn:
            users = conn.execute("SELECT COUNT(*) c FROM users").fetchone()["c"]
            attempts = conn.execute("SELECT COUNT(*) c FROM quiz_history").fetchone()["c"]
            avg_pct = conn.execute("SELECT COALESCE(AVG(percentage), 0) a FROM quiz_history").fetchone()["a"]
            return {"total_users": users, "total_attempts": attempts, "avg_percentage": round(avg_pct, 1)}
