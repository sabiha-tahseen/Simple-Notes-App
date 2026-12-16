from flask import Flask, request, jsonify, render_template
import sqlite3
from pathlib import Path

app = Flask(__name__)

# Keep the database beside this file, regardless of the terminal's working directory.
DATABASE = Path(__file__).with_name("notes.db")


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/notes", methods=["POST"])
def save_note():
    data = request.get_json(silent=True) or {}
    note_text = data.get("text", "")

    # Validate on the server: reject missing, non-string, empty, or whitespace-only notes.
    if not isinstance(note_text, str) or not note_text.strip():
        return jsonify({"error": "Note cannot be empty"}), 400

    with get_db_connection() as conn:
        conn.execute(
            "INSERT INTO notes (text) VALUES (?)",
            (note_text.strip(),)
        )

    return jsonify({"message": "Note saved successfully"}), 201


@app.route("/notes", methods=["GET"])
def get_notes():
    with get_db_connection() as conn:
        notes = conn.execute(
            "SELECT id, text, created_at FROM notes ORDER BY id DESC"
        ).fetchall()

    return jsonify([dict(note) for note in notes])


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
