from flask import Blueprint,render_template
from flask_login import login_required
commercial_bp =Blueprint("commercial_bp",__name__)

@commercial_bp.route("/")

@commercial_bp.route("/ss1_commercial",methods = ["GET","POST"])
@login_required
def ss1_commercial():
    return render_template("ss1_commercial.html")

@commercial_bp.route("/ss2_commercial",methods = ["GET","POST"])
@login_required
def ss2_commercial():
    return render_template("ss2_commercial.html")

@commercial_bp.route("/ss3_commercial",methods = ["GET","POST"])
@login_required
def literature():
    return render_template("ss3_commercial.html")