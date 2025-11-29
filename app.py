from flask import Flask
from flask_login import LoginManager
from models import db  # import the same db
from routes.auth_routes import auth_bp
from routes.dashboard_routes import dashboard_bp
from routes.science_routes import science_bp
from routes.commercial_routes import commercial_bp
from routes.art_routes import art_bp
import os

app = Flask(__name__)
app.secret_key = "your_secret_key"
basedir = os.path.abspath(os.path.dirname(__file__))
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(basedir, "instance/site.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Bind SQLAlchemy to app
db.init_app(app)

# Flask-Login setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "auth.login"

from models import User

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(science_bp)
app.register_blueprint(commercial_bp)
app.register_blueprint(art_bp)

# Create tables
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
n