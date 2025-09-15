from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models import User, Message

main = Blueprint('main', __name__)

@main.route("/")
def home():
    return render_template("home.html")

@main.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for("main.manager_dashboard" if user.is_manager else "main.employee_dashboard"))
        flash("Invalid username or password.")
    return render_template("login.html")

@main.route("/manager_dashboard", methods=["GET", "POST"])
@login_required
def manager_dashboard():
    if request.method == "POST":
        message_content = request.form.get("message")
        message = Message(content=message_content, sender_id=current_user.id)
        db.session.add(message)
        db.session.commit()
        flash("Message sent to all employees.")
    messages = Message.query.filter_by(sender_id=current_user.id).all()
    return render_template("manager_dashboard.html", messages=messages)

@main.route("/employee_dashboard", methods=["GET", "POST"])
@login_required
def employee_dashboard():
    if request.method == "POST":
        response_content = request.form.get("response")
        message_id = request.form.get("message_id")
        message = Message.query.get(message_id)
        if message:
            message.responses.append(response_content)
            db.session.commit()
            flash("Response sent to the manager.")
    messages = Message.query.all()
    return render_template("employee_dashboard.html", messages=messages)

@main.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("main.login"))

@main.route("/manager_login", methods=["GET", "POST"])
def manager_login():
    message = None
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        user = User.query.filter_by(username=username, role="manager").first()
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for("main.manager_dashboard"))
        message = "Invalid manager credentials."
    return render_template("manager_login.html", message=message)