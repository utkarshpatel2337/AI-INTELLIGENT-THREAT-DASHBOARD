from flask import Flask, render_template, request, redirect, flash, jsonify
from models import db, User, Scan, Contact
from ml_model import predict_threat
import random

from flask_login import (
    LoginManager,
    login_user,
    login_required,
    logout_user,
    current_user
)

from werkzeug.security import generate_password_hash, check_password_hash

# ================================
# 🚀 APP CONFIGURATION
# ================================
app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# ================================
# 🔐 LOGIN MANAGER
# ================================
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ================================
# 🏠 HOME
# ================================
@app.route("/")
def home():
    return redirect("/login")


# ================================
# 📝 SIGNUP
# ================================
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if not username or not password:
            flash("Please fill all fields ❌")
            return redirect("/signup")

        if User.query.filter_by(username=username).first():
            flash("User already exists ❌")
            return redirect("/signup")

        hashed_password = generate_password_hash(password)

        user = User(username=username, password=hashed_password)
        db.session.add(user)
        db.session.commit()

        flash("Account created successfully ✅")
        return redirect("/login")

    return render_template("signup.html")


# ================================
# 🔑 LOGIN
# ================================
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            login_user(user)
            flash("Login successful ✅")
            return redirect("/dashboard")

        flash("Invalid credentials ❌")

    return render_template("login.html")


# ================================
# 📊 DASHBOARD
# ================================
@app.route("/dashboard", methods=["GET", "POST"])
@login_required
def dashboard():
    if request.method == "POST":
        data = request.form.get("data")

        if not data:
            flash("Input cannot be empty ❌")
            return redirect("/dashboard")

        result, confidence = predict_threat(data)

        scan = Scan(
            input_data=data,
            result=result,
            confidence=confidence
        )

        db.session.add(scan)
        db.session.commit()

        flash("Scan completed ✅")

    scans = Scan.query.order_by(Scan.id.desc()).limit(10).all()

    return render_template("dashboard.html", scans=scans)


# ================================
# 🌐 SCAN API
# ================================
@app.route("/scan", methods=["POST"])
@login_required
def scan_api():
    try:
        data = request.json.get("data")

        if not data:
            return jsonify({"error": "No input provided"}), 400

        result, confidence = predict_threat(data)

        scan = Scan(
            input_data=data,
            result=result,
            confidence=confidence
        )

        db.session.add(scan)
        db.session.commit()

        return jsonify({
            "level": result,
            "confidence": confidence
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ================================
# 🌐 LIVE FEED API (NEW 🔥)
# ================================
@app.route('/live-feed')
@login_required
def live_feed():
    sample_data = [
        {"country": "USA", "attack": "Malware Attack", "level": "High"},
        {"country": "India", "attack": "Phishing URL", "level": "Medium"},
        {"country": "Germany", "attack": "DDoS Attempt", "level": "High"},
        {"country": "UK", "attack": "Spam Domain", "level": "Low"},
        {"country": "Canada", "attack": "Botnet Activity", "level": "Medium"}
    ]

    random.shuffle(sample_data)
    return jsonify(sample_data[:5])


# ================================
# 📜 HISTORY API
# ================================
@app.route('/get-history')
@login_required
def get_history():
    data = [
        {"name": "instagram", "risk": "Low", "percent": 15},
        {"name": "snapchat", "risk": "Low", "percent": 47},
        {"name": "malware attack", "risk": "High", "percent": 83},
        {"name": "google", "risk": "Low", "percent": 27}
    ]
    return jsonify(data)


# ================================
# 📩 CONTACT
# ================================
@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")

        if not name or not email or not message:
            flash("All fields required ❌")
            return redirect("/contact")

        msg = Contact(name=name, email=email, message=message)
        db.session.add(msg)
        db.session.commit()

        flash("Message sent successfully ✅")
        return redirect("/contact")

    return render_template("contact.html")


# ================================
# 🚪 LOGOUT
# ================================
@app.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Logged out successfully ✅")
    return redirect("/login")


# ================================
# 🚀 RUN APP
# ================================
if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)