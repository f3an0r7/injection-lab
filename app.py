from flask import Flask, request, render_template, redirect, url_for, session,render_template_string
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
import subprocess
import os
from functools import wraps
import secrets
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.exc import SQLAlchemyError
app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY",
    "dev-key-change-me"
)
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get(
    "DATABASE_URL",
    "sqlite:///orders.db"
)
app.config["SQLALCHEMY_BINDS"] = {
    "User": "sqlite:///users.db"
}
db = SQLAlchemy(app)

class orders(db.Model):
    ID = db.Column(db.Integer, primary_key=True)
    USERNAME = db.Column(db.String(100), nullable=False) 
    ORDER_ID = db.Column(db.Integer, nullable=False)
    ORDER_NAME = db.Column(db.String(100), nullable=False)
    ORDER_STATUS = db.Column(db.String(100), nullable=False)

class User(db.Model):
    __bind_key__ = "User"
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(100), nullable=False, default="user")

def init_db():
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
            USERNAME="lab_user",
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

def seed_users():
    with app.app_context():
        db.create_all()
        users = [
                (1,"admin", secrets.token_urlsafe(32), "admin"),
                (2,"alice", secrets.token_urlsafe(32), "user"),
                (3,"bob", secrets.token_urlsafe(32), "user"),
                (4,"lab_user", "CyberLab123!", "user"),
                (5,"guest", secrets.token_urlsafe(32), "user"),
            ]
    
        for id, username, password, role in users:
            existing_user = User.query.filter_by(
                username=username
            ).first()

            if existing_user is None:
                user = User()
                user.id = id
                user.username = username
                user.password = generate_password_hash(password)
                user.role = role

                db.session.add(user)
            db.session.commit()
    print("Users seeded.")


def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):

        if "user_id" not in session:
            return redirect(url_for("login"))

        return f(*args, **kwargs)

    return wrapper
     
@app.route("/")
def landing():
    return render_template("login.html")

@app.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            print("Stored password:", user.password)
            print("Password check:", check_password_hash(user.password, password))
            session.clear()
            session["user_id"] = user.id
            session["username"] = user.username

            return redirect(url_for("dashboard"))

        return "Invalid username or password", 401

    return redirect(url_for("landing")) 

@app.route("/orders")
@login_required
def getorders():
    orderid = request.args.get("orderid")
    username = session["username"]

    if not orderid :
         return render_template("orders.html")
    q= text(f"SELECT * FROM ORDERS WHERE ORDER_ID= :orderid AND USERNAME= :username")
    try:

        res = db.session.execute(q, {"username": username, "orderid": orderid})
        orders=res.fetchall()
        html = render_template("orders.html",orders=orders, error=res.fetchone())
        return html
    except SQLAlchemyError as e:
        db.session.rollback()
        return render_template(
            "orders.html",
            error=str(e)
        ), 500

@app.route("/ping")
@login_required
def ping():
    host = request.args.get("host")
    if not host:
         return render_template("ping.html")
    result = subprocess.run(
            ["ping", "-c", "4", host],
            shell=False,
            capture_output=True,
            text=True,
            timeout=10
        )
    html = render_template("ping.html", host=host, output=result.stdout, error=result.stderr)
    return html
    # return f"pinged : {host}\n output : {result.stdout}\n error : {result.stderr}"

@app.route("/hello")
@login_required
def hello():
    name = request.args.get("username")
    if not name:
         html = render_template("welcome.html")
         return html
    html = render_template("welcome.html", username=name)
    return html

@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html")

if __name__ == "__main__":
    seed_users()
    init_db()
    app.run()