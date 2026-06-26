from datetime import datetime
from extensions import db


class Application(db.Model):

    __tablename__ = "applications"

    application_id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id"),
        nullable=False
    )

    job_id = db.Column(
        db.Integer,
        db.ForeignKey("jobs.job_id"),
        nullable=False
    )

    resume = db.Column(
        db.String(255),
        nullable=False
    )

    status = db.Column(
        db.String(50),
        default="Applied"
    )

    applied_date = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    # Relationship with User
    user = db.relationship(
        "User",
        back_populates="applications"
    )

    # Relationship with Job
    job = db.relationship(
        "Job",
        back_populates="applications"
    )

    def __repr__(self):
        return f"<Application {self.application_id}>"