import os
import sqlite3
import time

from flask import Flask, jsonify

app = Flask(__name__)
BOOT_TIME = time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.db")


def _conn():
    conn = sqlite3.connect(DB)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS counter (id INTEGER PRIMARY KEY, n INTEGER)"
    )
    conn.execute("INSERT OR IGNORE INTO counter (id, n) VALUES (1, 0)")
    return conn


@app.route("/")
def index():
    conn = _conn()
    n = conn.execute("SELECT n FROM counter WHERE id=1").fetchone()[0]
    conn.close()
    return jsonify(counter=n, boot_time=BOOT_TIME)


@app.route("/hit")
def hit():
    conn = _conn()
    conn.execute("UPDATE counter SET n = n + 1 WHERE id=1")
    conn.commit()
    n = conn.execute("SELECT n FROM counter WHERE id=1").fetchone()[0]
    conn.close()
    return jsonify(counter=n, boot_time=BOOT_TIME)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8080")))
