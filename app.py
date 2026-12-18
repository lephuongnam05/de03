import os
from flask import Flask, render_template_string

app = Flask(__name__)
DATABASE_URL = os.getenv("DATABASE_URL")

if DATABASE_URL:                      # Docker / Render Postgres
    import psycopg2
    def get_conn():
        return psycopg2.connect(DATABASE_URL)
    ID_COL = "SERIAL PRIMARY KEY"
else:                                 # chạy local, không cần cài DB
    import sqlite3
    def get_conn():
        return sqlite3.connect("users.db")
    ID_COL = "INTEGER PRIMARY KEY AUTOINCREMENT"


def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(f"CREATE TABLE IF NOT EXISTS users (id {ID_COL}, name VARCHAR(100) NOT NULL)")
    cur.execute("SELECT COUNT(*) FROM users")
    if cur.fetchone()[0] == 0:
        for n in ["Nguyễn Văn An", "Trần Thị Bình", "Lê Văn Cường"]:
            cur.execute("INSERT INTO users (name) VALUES (%s)" % ("%s" if DATABASE_URL else "?"), (n,))
    conn.commit()
    conn.close()


init_db()

PAGE = """
<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Users</title>
<style>body{font-family:Arial;max-width:600px;margin:40px auto}
table{width:100%;border-collapse:collapse}th,td{border:1px solid #ccc;padding:8px;text-align:left}</style></head>
<body><h1>Danh sách users - version 1</h1>
<table><tr><th>ID</th><th>Name</th></tr>
{% for u in users %}<tr><td>{{ u[0] }}</td><td>{{ u[1] }}</td></tr>{% endfor %}
</table></body></html>
"""


@app.route("/")
def home():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM users ORDER BY id")
    users = cur.fetchall()
    conn.close()
    return render_template_string(PAGE, users=users)


if __name__ == "__main__":
    app.run(debug=True)
