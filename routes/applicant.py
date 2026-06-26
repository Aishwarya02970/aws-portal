from flask import Blueprint, render_template, request, redirect, session
from werkzeug.utils import secure_filename
import os

from extensions import db
from models.user import User
from models.job import Job
from models.application import Application

applicant_bp = Blueprint(
    "applicant",
    __name__,
    url_prefix="/applicant"
)


# ==========================
# Applicant Dashboard
# ==========================

@applicant_bp.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/login")

    return render_template("applicant/dashboard.html")


# ==========================
# View Jobs
# ==========================

@applicant_bp.route("/jobs")
def jobs():

    if "user" not in session:
        return redirect("/login")

    jobs = Job.query.all()

    return render_template(
        "applicant/jobs.html",
        jobs=jobs
    )


# ==========================
# Apply Job Page
# ==========================

@applicant_bp.route("/apply/<int:job_id>")
def apply_job(job_id):

    if "user" not in session:
        return redirect("/login")

    job = Job.query.get_or_404(job_id)

    return render_template(
        "applicant/apply_job.html",
        job=job
    )


# ==========================
# Submit Application
# ==========================

@applicant_bp.route("/submitApplication/<int:job_id>", methods=["POST"])
def submit_application(job_id):

    if "user" not in session:
        return redirect("/login")

    resume = request.files["resume"]

    filename = secure_filename(resume.filename)

    upload_folder = "static/uploads"

    os.makedirs(upload_folder, exist_ok=True)

    resume.save(os.path.join(upload_folder, filename))

    application = Application(
        user_id=session["user_id"],
        job_id=job_id,
        resume=filename,
        status="Applied"
    )

    db.session.add(application)
    db.session.commit()

    return redirect("/applicant/myapplications")


# ==========================
# My Applications
# ==========================

@applicant_bp.route("/myapplications")
def my_applications():

    if "user" not in session:
        return redirect("/login")

    applications = Application.query.filter_by(
        user_id=session["user_id"]
    ).all()

    return render_template(
        "applicant/my_applications.html",
        applications=applications
    )


# ==========================
# Applicant Profile
# ==========================

@applicant_bp.route("/profile")
def profile():

    if "user" not in session:
        return redirect("/login")

    user = User.query.get(session["user_id"])

    return render_template(
        "applicant/profile.html",
        user=user
    )


# ==========================
# Update Profile
# ==========================

@applicant_bp.route("/update-profile", methods=["POST"])
def update_profile():

    if "user" not in session:
        return redirect("/login")

    user = User.query.get(session["user_id"])

    user.fullname = request.form["fullname"]
    user.phone = request.form["phone"]
    user.address = request.form["address"]
    user.skills = request.form["skills"]
    user.qualification = request.form["qualification"]

    db.session.commit()

    return redirect("/applicant/profile")