import os
import sqlite3
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "notes.db")


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    with conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
    conn.close()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/notes", methods=["GET"])
def get_notes():
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT id, text, created_at FROM notes ORDER BY id DESC"
    ).fetchall()
    conn.close()
    notes = [
        {
            "id": row["id"],
            "text": row["text"],
            "created_at": row["created_at"],
        }
        for row in rows
    ]
    return jsonify(notes), 200


@app.route("/notes", methods=["POST"])
def create_note():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON payload."}), 400

    raw_text = data.get("text")
    if not isinstance(raw_text, str) or not raw_text.strip():
        return jsonify({"error": "Note text cannot be empty."}), 400

    clean_text = raw_text.strip()

    conn = get_db_connection()
    with conn:
        cursor = conn.execute(
            "INSERT INTO notes (text) VALUES (?)",
            (clean_text,),
        )
        note_id = cursor.lastrowid
        row = conn.execute(
            "SELECT id, text, created_at FROM notes WHERE id = ?",
            (note_id,),
        ).fetchone()
    conn.close()

    return jsonify(
        {
            "id": row["id"],
            "text": row["text"],
            "created_at": row["created_at"],
        }
    ), 201


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=True)
