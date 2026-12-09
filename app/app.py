import os, time
import psycopg2
from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

def conn():
    return psycopg2.connect(
        host=os.environ["DB_HOST"], port=os.environ.get("DB_PORT", "5432"),
        dbname=os.environ["DB_NAME"], user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"], connect_timeout=3)

def query(sql):
    for _ in range(10):  # БД может ещё стартовать
        try:
            with conn() as c, c.cursor() as cur:
                cur.execute(sql)
                return cur.fetchall()
        except psycopg2.OperationalError:
            time.sleep(1)
    raise RuntimeError("db unavailable")

@app.get("/health")
def health():
    return jsonify(status="ok")

@app.get("/api/items")
def items():
    rows = query("SELECT id, name FROM items ORDER BY id")
    return jsonify([{"id": r[0], "name": r[1]} for r in rows])

@app.get("/api/data")
def data():
    return items()

@app.get("/api/items/count")
def count():
    return str(query("SELECT COUNT(*) FROM items")[0][0])

@app.get("/")
def index():
    rows = query("SELECT id, name FROM items ORDER BY id")
    return render_template_string(
        "<h1>Items: <span id='count'>{{ rows|length }}</span></h1>"
        "<ul>{% for r in rows %}<li>{{ r[1] }}</li>{% endfor %}</ul>", rows=rows)
