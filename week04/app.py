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
    q = request.args.get("q")
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    if q:
        cur.execute("SELECT * FROM todos WHERE title LIKE ?", (f"%{q}%",))
    else:
        cur.execute("SELECT * FROM todos")
    rows = cur.fetchall()
    conn.close()

    if q and len(rows) == 0:
        return jsonify({"msg":"not found"}), 404

    result = []
    for row in rows:
        result.append({"id": row[0], "title": row[1], "done": row[2]})
    return jsonify(result)

@app.route("/todos", methods=["POST"])
def create_todo():
    data = request.get_json()
    if not data or "title" not in data:
        return jsonify({"msg":"bad request"}), 400

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("INSERT INTO todos(title, done) VALUES (?, 0)", (data["title"],))
    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    return jsonify({"id": new_id, "title": data["title"], "done": 0}), 201

if __name__ == "__main__":
    app.run(debug=True)

