from flask import Flask
from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = "hello"
app.config["SQLALCHEMY_DATABASE_URI"]="mysql://root:Adeoluwa2244@localhost/myweb"
app.config["SQLALCHEMY_TRACK_MODIFICATION"]= False

db = SQLAlchemy(app)


class Users(db.Model,UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    Username = db.Column(db.String(50),nullable = False)
    email = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(1000), nullable=False)

    
with app.app_context():
    db.create_all()