import os

class Config:

    SECRET_KEY = "jobportal_secret_2026"

    SQLALCHEMY_DATABASE_URI = \
        "mysql+pymysql://root:root@localhost/awsjobportal"

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOAD_FOLDER = os.path.join("static", "uploads")

    MAX_CONTENT_LENGTH = 5 * 1024 * 1024

    ALLOWED_EXTENSIONS = {"pdf", "doc", "docx"}