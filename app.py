from flask import Flask, request, render_template, render_template_string
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
import subprocess

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///orders.db"
db = SQLAlchemy(app)

class orders(db.Model):
    ID = db.Column(db.Integer, primary_key=True)
    USERNAME = db.Column(db.String(100), nullable=False) 
    ORDER_ID = db.Column(db.Integer, nullable=False)
    ORDER_NAME = db.Column(db.String(100), nullable=False)
    ORDER_STATUS = db.Column(db.String(100), nullable=False)

@app.route("/orders")
def getorders():
    orderid = request.args.get("orderid")
    if not orderid:
         return render_template("orders.html")
    q= f"SELECT * FROM ORDERS WHERE ORDER_ID={orderid}"
    res = db.session.execute(text(q))
    orders=res.fetchall()
    html = render_template("orders.html",orders=orders)
    return html

@app.route("/ping")
def ping():
    host = request.args.get("host")
    if not host:
         return render_template("ping.html")
    result = subprocess.run(f"ping -c 4 {host}",shell=True, capture_output=True)
    html = render_template("ping.html", host=host, output=result.stdout, error=result.stderr)
    return html
    # return f"pinged : {host}\n output : {result.stdout}\n error : {result.stderr}"

@app.route("/welcome")
def hello():
    name = request.args.get("username")
    if not name:
         html = render_template("welcome.html")
         return html
    html = render_template_string(f"<h1>Welcome, {name}</h1>")
    return html

if __name__ == "__main__":
    
    with app.app_context():
        db.create_all()

# seed data

        test_orders = [
        orders(
            ID = 1,
            USERNAME="admin",
            ORDER_ID=1001,
            ORDER_NAME="Laptop",
            ORDER_STATUS="shipped"
        ),
        orders(
            ID = 2,
            USERNAME="alice",
            ORDER_ID=1002,
            ORDER_NAME="Keyboard",
            ORDER_STATUS="pending"
        ),
        orders(
            ID = 3,
            USERNAME="bob",
            ORDER_ID=1003,
            ORDER_NAME="Monitor",
            ORDER_STATUS="delivered"
        ),
        orders(
            ID = 4,
            USERNAME="alice",
            ORDER_ID=1004,
            ORDER_NAME="Mouse",
            ORDER_STATUS="cancelled"
        ),
        orders(
            ID = 5,
            USERNAME="guest",
            ORDER_ID=1005,
            ORDER_NAME="USB Drive",
            ORDER_STATUS="pending"
        ),
        ]

        # insert seed data into db

        if db.session.query(orders).count() == 0:
                db.session.add_all(test_orders)
                db.session.commit()
                print("Seed data inserted!")
        else:
                print("table already contains data.")
    app.run()