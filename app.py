from flask import Flask
from config import Config
from extensions import db


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)

    # Import Models
    from models.user import User
    from models.company import Company
    from models.job import Job
    from models.application import Application

    # Import Blueprints
    from routes.main import main_bp
    from routes.auth import auth_bp
    from routes.recruiter import recruiter_bp
    from routes.applicant import applicant_bp
    from routes.admin import admin_bp

    # Register Blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(recruiter_bp)
    app.register_blueprint(applicant_bp)
    app.register_blueprint(admin_bp)

    # Create Database Tables
    with app.app_context():
        try:
            db.create_all()
            print("✅ Database tables created successfully!")
        except Exception as e:
            print("❌ Error creating database tables:")
            print(e)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)