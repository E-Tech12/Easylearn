from flask import Blueprint, redirect, request, render_template, url_for, flash
from werkzeug.security import check_password_hash, generate_password_hash
from flask_login import login_user, login_required, logout_user
from models import User, db

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):
            login_user(user)

            route_name = f"{user.class_level.lower()}_{user.department.lower()}"
            return redirect(url_for(route_name))

        flash("Invalid user credentials.")
        return redirect(url_for("auth.login"))

    return render_template("login.html")


@auth_bp.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")
        firstname = request.form.get("firstname")
        lastname = request.form.get("lastname")
        class_level = request.form.get("class_level")
        department = request.form.get("department")

        if User.query.filter_by(email=email).first():
            flash("User already exists. Please log in.")
            return redirect(url_for("auth.login"))

        hashed_password = generate_password_hash(password)

        new_user = User(
            email=email,
            password=hashed_password,
            firstname=firstname,
            lastname=lastname,
            class_level=class_level,
            department=department
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Account successfully created! Please log in.")
        return redirect(url_for("auth.login"))

    return render_template("signup.html")


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Logged out successfully.")
    return redirect(url_for("auth.login"))
