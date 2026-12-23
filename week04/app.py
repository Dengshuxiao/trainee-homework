from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
DB_FILE = "todo.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def get_conn():
    return sqlite3.connect(DB_FILE)

@app.route("/todos", methods=["GET"])
def get_todos():
    q = request.args.get("q")
    conn = get_conn()
    cur = conn.cursor()
    if q:
        cur.execute("SELECT id, content FROM todos WHERE content LIKE ?", (f"%{q}%",))
    else:
        cur.execute("SELECT id, content FROM todos")
    rows = cur.fetchall()
    conn.close()

    result = [{"id": r[0], "content": r[1]} for r in rows]
    if not result:
        return jsonify({"msg": "not found"}), 404
    return jsonify(result)

@app.route("/todos", methods=["POST"])
def add_todo():
    try:
        data = request.get_json()
    except Exception:
        return jsonify({"msg": "invalid request format"}), 400

    if not data or "content" not in data or not isinstance(data["content"], str):
        return jsonify({"msg": "invalid content"}), 400

    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO todos (content) VALUES (?)", (data["content"],))
    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    return jsonify({"id": new_id, "content": data["content"]}), 201

@app.route("/todos/<int:id>", methods=["PUT"])
def update_todo(id):
    try:
        data = request.get_json()
    except Exception:
        return jsonify({"msg": "invalid request format"}), 400

    if not data or "content" not in data or not isinstance(data["content"], str):
        return jsonify({"msg": "invalid content"}), 400

    conn = get_conn()
    cur = conn.cursor()
    cur.execute("UPDATE todos SET content = ? WHERE id = ?", (data["content"], id))
    conn.commit()
    affected = cur.rowcount
    conn.close()
    if affected == 0:
        return jsonify({"msg": "not found"}), 404
    return jsonify({"id": id, "content": data["content"]})

@app.route("/todos/<int:id>", methods=["DELETE"])
def delete_todo(id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM todos WHERE id = ?", (id,))
    conn.commit()
    affected = cur.rowcount
    conn.close()
    if affected == 0:
        return jsonify({"msg": "not found"}), 404
    return jsonify({"msg": "delete success"})

if __name__ == "__main__":
    init_db()
    app.run(debug=True)

