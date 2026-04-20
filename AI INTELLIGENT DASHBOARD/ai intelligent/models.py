from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()

# ---------------- USER ----------------
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(200))


# ---------------- SCAN ----------------
class Scan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    input_data = db.Column(db.String(500))
    result = db.Column(db.String(50))
    confidence = db.Column(db.Integer)


# ---------------- CONTACT ----------------
class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    message = db.Column(db.String(500))