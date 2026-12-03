"""
Secure Pipeline Demo - a tiny Flask app.

VERSION 1 (vulnerable on purpose):
This file contains two deliberate security flaws so that the
automated security pipeline can catch them.
"""
import sqlite3

from flask import Flask, jsonify, request

app = Flask(__name__)
DB_FILE = "users.db"

# FLAW 1: a secret written directly into the code (hard-coded API key).
# Anyone who can see the repository can see this key.
API_KEY = "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08"


def init_db():
    con = sqlite3.connect(DB_FILE)
    con.execute(
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, email TEXT)"
    )
    if con.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
        con.executemany(
            "INSERT INTO users (name, email) VALUES (?, ?)",
            [("alice", "alice@example.com"), ("bob", "bob@example.com"), ("carol", "carol@example.com")],
        )
    con.commit()
    con.close()


@app.route("/")
def home():
    return "Secure Pipeline Demo. Try: /user?name=alice"


@app.route("/user")
def get_user():
    name = request.args.get("name", "")
    con = sqlite3.connect(DB_FILE)
    # FLAW 2: SQL injection. User input is glued directly into the SQL query.
    query = "SELECT id, name, email FROM users WHERE name = '" + name + "'"
    rows = con.execute(query).fetchall()
    con.close()
    return jsonify([{"id": r[0], "name": r[1], "email": r[2]} for r in rows])


if __name__ == "__main__":
    init_db()
    app.run(port=5000)
