from flask import Blueprint, render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash

from extensions import db
from models.user import User

auth_bp = Blueprint("auth", __name__)


# ==========================
# Home
# ==========================

@auth_bp.route("/")
def home():
    return render_template("index.html")


# ==========================
# Register Page
# ==========================

@auth_bp.route("/register")
def register():
    return render_template("register.html")


# ==========================
# Save User
# ==========================

@auth_bp.route("/registerUser", methods=["POST"])
def registerUser():

    fullname = request.form["fullname"]
    email = request.form["email"]
    phone = request.form["phone"]
    password = request.form["password"]
    role = request.form["role"]

    existing = User.query.filter_by(email=email).first()

    if existing:
        return "Email already registered."

    new_user = User(
        fullname=fullname,
        email=email,
        phone=phone,
        password=generate_password_hash(password),
        role=role
    )

    db.session.add(new_user)
    db.session.commit()

    return redirect("/login")


# ==========================
# Login Page
# ==========================

@auth_bp.route("/login")
def login():
    return render_template("login.html")


# ==========================
# Login User
# ==========================

@auth_bp.route("/loginUser", methods=["POST"])
def loginUser():

    email = request.form["email"]
    password = request.form["password"]

    user = User.query.filter_by(email=email).first()

    if user and check_password_hash(user.password, password):

        session["user"] = user.fullname
        session["user_id"] = user.user_id
        session["role"] = user.role

        if user.role == "Applicant":
            return redirect("/applicant/dashboard")

        elif user.role == "Recruiter":
            return redirect("/recruiter/dashboard")

        elif user.role == "Admin":
            return redirect("/admin/dashboard")

    return "Invalid Email or Password"


# ==========================
# Logout
# ==========================

@auth_bp.route("/logout")
def logout():

    session.clear()

    return redirect("/")