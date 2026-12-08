from flask import Flask, render_template, request, redirect, url_for, session

import validation
from models import db, Reservation, Admin
from seating import get_cost_matrix

app = Flask(__name__)
app.config.from_object("config")
db.init_app(app)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/reserve", methods=["GET", "POST"])
def reserve():
    # reserve seat
    return render_template("reserve.html")


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    # admin login
    return render_template("admin_login.html")


@app.route("/admin")
def admin():
    # admin page
    return render_template("admin.html")


@app.route("/admin/delete/<int:reservation_id>", methods=["POST"])
def delete_reservation(reservation_id):
    # delete reservation
    return redirect(url_for("admin"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
