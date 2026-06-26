from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

# SQLAlchemy Database Object
db = SQLAlchemy()

# Flask Login Manager
login_manager = LoginManager()

# Login page
login_manager.login_view = "auth.login"

# Message shown when login is required
login_manager.login_message = "Please login to continue."

# Bootstrap alert category
login_manager.login_message_category = "warning"