from extensions import db


class Company(db.Model):

    __tablename__ = "companies"

    company_id = db.Column(
        db.Integer,
        primary_key=True
    )

    recruiter_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id"),
        nullable=False
    )

    company_name = db.Column(
        db.String(150),
        nullable=False
    )

    industry = db.Column(
        db.String(100)
    )

    website = db.Column(
        db.String(200)
    )

    email = db.Column(
        db.String(120)
    )

    phone = db.Column(
        db.String(20)
    )

    address = db.Column(
        db.Text
    )

    location = db.Column(
        db.String(100)
    )

    description = db.Column(
        db.Text
    )

    logo = db.Column(
        db.String(200),
        default="company.png"
    )

    jobs = db.relationship(
        "Job",
        back_populates="company",
        lazy=True
    )

    def __repr__(self):
        return f"<Company {self.company_name}>"