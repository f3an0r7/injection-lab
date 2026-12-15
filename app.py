from flask import Flask, request
import sqlite3
import subprocess
app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/orders")
def orders():
    status = request.args.get("status")
    q= f"SELECT * FROM ORDERS WHERE STATUS={status}"
    conn=get_db()
    res = conn.execute(q).fetchone()
    conn.close
    return res

@app.route("/ping")
def ping():
    host = request.args.get("host")
    subprocess.run(f"ping -c 4 {host}",shell=True)
    return f"pinged{host}"

@app.route("/hello")
def hello():
    name = request.args.get("name")
    html = f"<HTML><body><h1>Hello, {name}"
    return html

if __name__ == "__main__":
    app.run(debug=True)