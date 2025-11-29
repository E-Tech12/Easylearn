from flask import Blueprint,render_template
from flask_login import login_required
art_bp =Blueprint("art_bp",__name__)

# <----------All Art Routes---------->
@art_bp.route("/ss1_art",methods = ["POST","GET"])
@login_required
def ss1_art():
    return render_template("ss1_art.html")

@art_bp.route("/ss1_crs",methods = ["GET","POST"])
@login_required
def ss1crs():
    return render_template("crs1.html")

@art_bp.route("/ss1_1rs",methods = ["GET","POST"])
@login_required
def ss1irs():
    return render_template("1rs1.html")

@art_bp.route("/ss2_art",methods = ["GET","POST"])
@login_required
def ss2_art():
    return render_template("ss2_art.html")

@art_bp.route("/ss3_art",methods = ["GET","POST"])
@login_required
def ss3_art():
    return render_template("ss3_art.html")

@art_bp.route("/gov")
def gov():
    return render_template("gov.html")
