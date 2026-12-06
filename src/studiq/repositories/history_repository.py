import json
import sqlite3
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).resolve().parents[3] / "studiq_history.db"

def _get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with _get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                doc_id TEXT UNIQUE,
                title TEXT,
                source_type TEXT,
                source_name TEXT,
                summary_style TEXT,
                summary_json TEXT,
                quiz_json TEXT,
                metrics_json TEXT,
                chunks_json TEXT,
                last_score INTEGER,
                created_at TEXT
            )
        """)
        conn.commit()

def save_study_session(
    doc_id: str,
    title: str,
    source_type: str,
    source_name: str,
    summary: dict,
    quiz: dict,
    metrics: dict,
    chunks: list[dict],
    last_score: int | None = None
):
    init_db()
    now = datetime.now().strftime("%d %b %Y, %H:%M")
    with _get_connection() as conn:
        conn.execute("""
            INSERT INTO history (
                doc_id, title, source_type, source_name, summary_style,
                summary_json, quiz_json, metrics_json, chunks_json, last_score, created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(doc_id) DO UPDATE SET
                summary_style = excluded.summary_style,
                summary_json = excluded.summary_json,
                quiz_json = excluded.quiz_json,
                metrics_json = excluded.metrics_json,
                chunks_json = excluded.chunks_json,
                last_score = COALESCE(excluded.last_score, history.last_score),
                created_at = excluded.created_at
        """, (
            doc_id,
            title,
            source_type,
            source_name,
            summary.get("style", "bullet_points"),
            json.dumps(summary, ensure_ascii=False),
            json.dumps(quiz, ensure_ascii=False),
            json.dumps(metrics, ensure_ascii=False),
            json.dumps(chunks, ensure_ascii=False),
            last_score,
            now
        ))
        conn.commit()

def update_quiz_score(doc_id: str, score: int):
    init_db()
    with _get_connection() as conn:
        conn.execute("UPDATE history SET last_score = ? WHERE doc_id = ?", (score, doc_id))
        conn.commit()

def get_all_history() -> list[dict]:
    init_db()
    with _get_connection() as conn:
        rows = conn.execute("SELECT * FROM history ORDER BY id DESC").fetchall()
    results = []
    for r in rows:
        results.append({
            "id": r["id"],
            "doc_id": r["doc_id"],
            "title": r["title"],
            "source_type": r["source_type"],
            "source_name": r["source_name"],
            "summary_style": r["summary_style"],
            "summary": json.loads(r["summary_json"]),
            "quiz": json.loads(r["quiz_json"]),
            "metrics": json.loads(r["metrics_json"]),
            "chunks": json.loads(r["chunks_json"]),
            "last_score": r["last_score"],
            "created_at": r["created_at"],
        })
    return results

def delete_history_item(doc_id: str):
    init_db()
    with _get_connection() as conn:
        conn.execute("DELETE FROM history WHERE doc_id = ?", (doc_id,))
        conn.commit()