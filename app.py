"""
Secure Pipeline Demo - a tiny Flask app.

VERSION 1 (vulnerable on purpose):
This file contains two deliberate security flaws so that the
automated security pipeline can catch them.
"""
import os
import sqlite3

from flask import Flask, jsonify, request

app = Flask(__name__)
DB_FILE = "users.db"

# FIX 1: the secret comes from the environment, never from the code.
API_KEY = os.environ.get("API_KEY")
PAYMENT_API_KEY = "2a97516c354b68848cdbd8f54a226a0a55b21ed138e207ad6c5cbb9c00aa5aea"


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
    # FIX 2: parameterised query.
    rows = con.execute(
        "SELECT id, name, email FROM users WHERE name = ?", (name,)
    ).fetchall()
    con.close()
    return jsonify([{"id": r[0], "name": r[1], "email": r[2]} for r in rows])


if __name__ == "__main__":
    init_db()
    app.run(port=5000)
