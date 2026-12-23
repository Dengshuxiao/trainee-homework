from flask import Flask, jsonify, request
import sqlite3

app = Flask(__name__)
DB_PATH = "todo.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('''
    CREATE TABLE IF NOT EXISTS todos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        done INTEGER DEFAULT 0
    )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route("/todos", methods=["GET"])
def get_todos():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    rows = cur.execute("SELECT * FROM todos").fetchall()
    conn.close()
    result = []
    for row in rows:
        result.append({"id": row[0], "title": row[1], "done": row[2]})
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)

