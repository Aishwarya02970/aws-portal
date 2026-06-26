from flask import Blueprint, render_template, request, redirect, session
from datetime import datetime

from extensions import db
from models.company import Company
from models.job import Job
from models.application import Application

recruiter_bp = Blueprint(
    "recruiter",
    __name__,
    url_prefix="/recruiter"
)


# ==========================
# Recruiter Dashboard
# ==========================

@recruiter_bp.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/login")

    return render_template("recruiter/dashboard.html")


# ==========================
# Add Company Page
# ==========================

@recruiter_bp.route("/add-company")
def add_company():

    if "user" not in session:
        return redirect("/login")

    return render_template("recruiter/add_company.html")


# ==========================
# Save Company
# ==========================

@recruiter_bp.route("/save-company", methods=["POST"])
def save_company():

    if "user" not in session:
        return redirect("/login")

    company = Company(

        recruiter_id=session["user_id"],

        company_name=request.form["company_name"],

        industry=request.form["industry"],

        website=request.form["website"],

        email=request.form["email"],

        phone=request.form["phone"],

        address=request.form["address"],

        description=request.form["description"]

    )

    db.session.add(company)
    db.session.commit()

    return redirect("/recruiter/company-profile")


# ==========================
# Company Profile
# ==========================

@recruiter_bp.route("/company-profile")
def company_profile():

    if "user" not in session:
        return redirect("/login")

    company = Company.query.filter_by(
        recruiter_id=session["user_id"]
    ).first()

    return render_template(
        "recruiter/company_profile.html",
        company=company
    )


# ==========================
# Add Job Page
# ==========================

@recruiter_bp.route("/add-job")
def add_job():

    if "user" not in session:
        return redirect("/login")

    companies = Company.query.filter_by(
        recruiter_id=session["user_id"]
    ).all()

    return render_template(
        "recruiter/add_job.html",
        companies=companies
    )


# ==========================
# Save Job
# ==========================

@recruiter_bp.route("/save-job", methods=["POST"])
def save_job():

    company_id = request.form["company_id"]

    title = request.form["title"]

    description = request.form["description"]

    skills = request.form["skills"]

    salary = request.form["salary"]

    location = request.form["location"]

    experience = request.form["experience"]

    job_type = request.form["job_type"]

    deadline = request.form["deadline"]

    job = Job(

        company_id=company_id,

        title=title,

        description=description,

        skills=skills,

        salary=salary,

        location=location,

        experience=experience,

        job_type=job_type,

        deadline=datetime.strptime(
            deadline,
            "%Y-%m-%d"
        )

    )

    db.session.add(job)
    db.session.commit()

    return redirect("/recruiter/view-jobs")
# ==========================
# View Jobs
# ==========================

@recruiter_bp.route("/view-jobs")
def view_jobs():

    if "user" not in session:
        return redirect("/login")

    companies = Company.query.filter_by(
        recruiter_id=session["user_id"]
    ).all()

    company_ids = [company.company_id for company in companies]

    jobs = Job.query.filter(
        Job.company_id.in_(company_ids)
    ).all()

    return render_template(
        "recruiter/view_jobs.html",
        jobs=jobs
    )


# ==========================
# Edit Job
# ==========================

@recruiter_bp.route("/edit-job/<int:job_id>")
def edit_job(job_id):

    if "user" not in session:
        return redirect("/login")

    job = Job.query.get_or_404(job_id)

    companies = Company.query.filter_by(
        recruiter_id=session["user_id"]
    ).all()

    return render_template(
        "recruiter/edit_job.html",
        job=job,
        companies=companies
    )


# ==========================
# Update Job
# ==========================

@recruiter_bp.route("/update-job/<int:job_id>", methods=["POST"])
def update_job(job_id):

    job = Job.query.get_or_404(job_id)

    job.company_id = request.form["company_id"]
    job.title = request.form["title"]
    job.description = request.form["description"]
    job.skills = request.form["skills"]
    job.salary = request.form["salary"]
    job.location = request.form["location"]
    job.experience = request.form["experience"]
    job.job_type = request.form["job_type"]
    job.deadline = datetime.strptime(
        request.form["deadline"],
        "%Y-%m-%d"
    )

    db.session.commit()

    return redirect("/recruiter/view-jobs")


# ==========================
# Delete Job
# ==========================

@recruiter_bp.route("/delete-job/<int:job_id>")
def delete_job(job_id):

    if "user" not in session:
        return redirect("/login")

    job = Job.query.get_or_404(job_id)

    db.session.delete(job)

    db.session.commit()

    return redirect("/recruiter/view-jobs")


# ==========================
# View Applicants
# ==========================

@recruiter_bp.route("/applicants/<int:job_id>")
def applicants(job_id):

    if "user" not in session:
        return redirect("/login")

    applications = Application.query.filter_by(
        job_id=job_id
    ).all()

    return render_template(
        "recruiter/applicants.html",
        applications=applications
    )


# ==========================
# Shortlist Applicant
# ==========================

@recruiter_bp.route("/shortlist/<int:application_id>")
def shortlist(application_id):

    application = Application.query.get_or_404(application_id)

    application.status = "Shortlisted"

    db.session.commit()

    return redirect(
        f"/recruiter/applicants/{application.job_id}"
    )


# ==========================
# Reject Applicant
# ==========================

@recruiter_bp.route("/reject/<int:application_id>")
def reject(application_id):

    application = Application.query.get_or_404(application_id)

    application.status = "Rejected"

    db.session.commit()

    return redirect(
        f"/recruiter/applicants/{application.job_id}"
    )
# ==========================
# Edit Company
# ==========================

@recruiter_bp.route("/edit-company/<int:company_id>")
def edit_company(company_id):

    if "user" not in session:
        return redirect("/login")

    company = Company.query.get_or_404(company_id)

    return render_template(
        "recruiter/edit_company.html",
        company=company
    )


# ==========================
# Update Company
# ==========================

@recruiter_bp.route("/update-company/<int:company_id>", methods=["POST"])
def update_company(company_id):

    if "user" not in session:
        return redirect("/login")

    company = Company.query.get_or_404(company_id)

    company.company_name = request.form["company_name"]
    company.industry = request.form["industry"]
    company.website = request.form["website"]
    company.email = request.form["email"]
    company.phone = request.form["phone"]
    company.address = request.form["address"]
    company.description = request.form["description"]

    db.session.commit()

    return redirect("/recruiter/company-profile")


# ==========================
# Recruiter Logout
# ==========================

@recruiter_bp.route("/logout")
def recruiter_logout():

    session.clear()

    return redirect("/login")
from flask import render_template

@recruiter_bp.route("/profile")
def profile():
    return render_template("recruiter/profile.html")
@recruiter_bp.route("/applicants")
def all_applicants():

    if "user" not in session:
        return redirect("/login")

    companies = Company.query.filter_by(
        recruiter_id=session["user_id"]
    ).all()

    company_ids = [c.company_id for c in companies]

    jobs = Job.query.filter(
        Job.company_id.in_(company_ids)
    ).all()

    job_ids = [j.job_id for j in jobs]

    applications = Application.query.filter(
        Application.job_id.in_(job_ids)
    ).all()

    return render_template(
        "recruiter/applicants.html",
        applications=applications
    )