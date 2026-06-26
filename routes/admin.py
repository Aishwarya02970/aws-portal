from flask import Blueprint, render_template, redirect, session
from extensions import db
from models.user import User
from models.company import Company
from models.job import Job
from models.application import Application

admin_bp = Blueprint(
    "admin",
    __name__,
    url_prefix="/admin"
)


# ==========================
# Dashboard
# ==========================

@admin_bp.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/login")

    total_users = User.query.count()
    total_companies = Company.query.count()
    total_jobs = Job.query.count()
    total_applications = Application.query.count()

    return render_template(
        "admin/dashboard.html",
        total_users=total_users,
        total_companies=total_companies,
        total_jobs=total_jobs,
        total_applications=total_applications
    )


# ==========================
# Users
# ==========================

@admin_bp.route("/users")
def users():

    if "user" not in session:
        return redirect("/login")

    users = User.query.all()

    return render_template(
        "admin/users.html",
        users=users
    )


# ==========================
# Companies
# ==========================

@admin_bp.route("/companies")
def companies():

    if "user" not in session:
        return redirect("/login")

    companies = Company.query.all()

    return render_template(
        "admin/companies.html",
        companies=companies
    )


# ==========================
# Jobs
# ==========================

@admin_bp.route("/jobs")
def jobs():

    if "user" not in session:
        return redirect("/login")

    jobs = Job.query.all()

    return render_template(
        "admin/jobs.html",
        jobs=jobs
    )


# ==========================
# Applications
# ==========================

@admin_bp.route("/applications")
def applications():

    if "user" not in session:
        return redirect("/login")

    applications = Application.query.all()

    return render_template(
        "admin/applications.html",
        applications=applications
    )


# ==========================
# Reports
# ==========================

@admin_bp.route("/reports")
def reports():

    if "user" not in session:
        return redirect("/login")

    total_users = User.query.count()
    total_companies = Company.query.count()
    total_jobs = Job.query.count()
    total_applications = Application.query.count()

    return render_template(
        "admin/reports.html",
        total_users=total_users,
        total_companies=total_companies,
        total_jobs=total_jobs,
        total_applications=total_applications
    )


# ==========================
# Delete User
# ==========================

@admin_bp.route("/delete-user/<int:user_id>")
def delete_user(user_id):

    if "user" not in session:
        return redirect("/login")

    user = User.query.get_or_404(user_id)

    db.session.delete(user)
    db.session.commit()

    return redirect("/admin/users")


# ==========================
# Delete Company
# ==========================

@admin_bp.route("/delete-company/<int:company_id>")
def delete_company(company_id):

    if "user" not in session:
        return redirect("/login")

    company = Company.query.get_or_404(company_id)

    db.session.delete(company)
    db.session.commit()

    return redirect("/admin/companies")


# ==========================
# Delete Job
# ==========================

@admin_bp.route("/delete-job/<int:job_id>")
def delete_job(job_id):

    if "user" not in session:
        return redirect("/login")

    job = Job.query.get_or_404(job_id)

    db.session.delete(job)
    db.session.commit()

    return redirect("/admin/jobs")