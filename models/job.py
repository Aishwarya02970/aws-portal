from datetime import datetime
from extensions import db


class Job(db.Model):

    __tablename__ = "jobs"

    job_id = db.Column(
        db.Integer,
        primary_key=True
    )

    company_id = db.Column(
        db.Integer,
        db.ForeignKey("companies.company_id"),
        nullable=False
    )

    title = db.Column(
        db.String(150),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=False
    )

    skills = db.Column(
        db.String(255)
    )

    salary = db.Column(
        db.String(50)
    )

    location = db.Column(
        db.String(100)
    )

    experience = db.Column(
        db.String(50)
    )

    job_type = db.Column(
        db.String(50)
    )

    deadline = db.Column(
        db.Date
    )

    posted_date = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    # Relationship with Company
    company = db.relationship(
        "Company",
        back_populates="jobs"
    )

    # Relationship with Application
    applications = db.relationship(
        "Application",
        back_populates="job",
        lazy=True
    )

    def __repr__(self):
        return f"<Job {self.title}>"