import random
import sqlite3
import time

from flask import Flask, jsonify, request, send_file

app = Flask(__name__)
DB = "crm.db"
STAGES = ["Lead", "Submitted", "Approved", "Settled"]


def query(sql, args=()):
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    with con:
        cur = con.execute(sql, args)
        rows = [dict(r) for r in cur.fetchall()]
        new_id = cur.lastrowid
    con.close()
    return rows, new_id


def init_db():
    query("DROP TABLE IF EXISTS clients")
    query("DROP TABLE IF EXISTS applications")
    query("CREATE TABLE clients (id INTEGER PRIMARY KEY, name TEXT, email TEXT)")
    query("CREATE TABLE applications (id INTEGER PRIMARY KEY, client_id INTEGER,"
          " loan_amount REAL, property_value REAL, stage TEXT)")
    for name, email in [("Maria Jones", "maria@example.com"), ("Peter Smith", "peter@example.com")]:
        query("INSERT INTO clients (name, email) VALUES (?, ?)", (name, email))


def error(message, code=400):
    return jsonify(error=message), code


@app.get("/")
def home():
    return send_file("index.html")


@app.get("/api/clients")
def list_clients():
    time.sleep(random.uniform(0.1, 0.9))
    return jsonify(query("SELECT * FROM clients")[0])


@app.post("/api/clients")
def create_client():
    data = request.get_json(silent=True) or {}
    name, email = data.get("name", "").strip(), data.get("email", "").strip()
    if not name or not email:
        return error("Name and email are required")
    _, new_id = query("INSERT INTO clients (name, email) VALUES (?, ?)", (name, email))
    return jsonify(id=new_id, name=name, email=email), 201


@app.get("/api/applications")
def list_applications():
    return jsonify(query("SELECT * FROM applications")[0])


@app.post("/api/applications")
def create_application():
    data = request.get_json(silent=True) or {}
    client_id = data.get("client_id")
    loan, value = data.get("loan_amount"), data.get("property_value")
    if not query("SELECT id FROM clients WHERE id = ?", (client_id,))[0]:
        return error("Client not found", 404)
    if not all(isinstance(x, (int, float)) and x > 0 for x in (loan, value)):
        return error("Amounts must be positive numbers")
    if int(loan * 100 / value) > 95:
        return error("LVR above 95% is not allowed")
    _, new_id = query("INSERT INTO applications (client_id, loan_amount, property_value, stage)"
                      " VALUES (?, ?, ?, ?)", (client_id, loan, value, STAGES[0]))
    return jsonify(id=new_id, stage=STAGES[0]), 201


@app.patch("/api/applications/<int:app_id>")
def move_application(app_id):
    rows = query("SELECT * FROM applications WHERE id = ?", (app_id,))[0]
    if not rows:
        return error("Application not found", 404)
    stage = (request.get_json(silent=True) or {}).get("stage")
    if stage not in STAGES or STAGES.index(stage) != STAGES.index(rows[0]["stage"]) + 1:
        return error("Stage can only move one step forward")
    query("UPDATE applications SET stage = ? WHERE id = ?", (stage, app_id))
    return jsonify(id=app_id, stage=stage)


if __name__ == "__main__":
    init_db()
    app.run(port=5000)
