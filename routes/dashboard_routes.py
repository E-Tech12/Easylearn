from flask import Blueprint,render_template
from flask_login import login_required
dashboard_bp =Blueprint("dashboard_bp",__name__)

@dashboard_bp.route("/")
def home():
    return render_template("base.html" )

@dashboard_bp.route("/about")
@login_required
def about():
    return render_template("about.html")