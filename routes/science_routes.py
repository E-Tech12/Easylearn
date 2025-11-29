from flask import Blueprint,render_template
from flask_login import login_required
science_bp =Blueprint("science_bp",__name__)


# <------------All Science Routes------------->
@science_bp.route("/user/<usr>")
@login_required
def user(usr):
    return f"<h1>Hello {usr}</h1>"

@science_bp.route("/about",methods = ["GET","POST"])
@login_required
def about():
    return render_template("about.html")

@science_bp.route("/ss1_science",methods = ["GET","POST"])
@login_required
def ss1_science():
    return render_template("ss1_science.html")

@science_bp.route("/ss1_phs",methods = ["GET","POST"])
@login_required
def ss1phs():
    return render_template("phs1.html")

@science_bp.route("/ss1_chm",methods = ["GET","POST"])
@login_required
def ss1chm():
    return render_template("chs1.html")


@science_bp.route("/ss2_science",methods = ["GET","POST"])
@login_required
def ss2_science():
    return render_template("ss2_science.html")

@science_bp.route("/ss2_phs",methods = ["GET","POST"])
@login_required
def ss2phs():
    return render_template("phs2.html")

@science_bp.route("/ss2_chm",methods = ["GET","POST"])
@login_required
def ss2chm():
    return render_template("chm2.html")

@science_bp.route("/ss3_science",methods = ["GET","POST"])
@login_required
def ss3_science():
    return render_template("ss3_science.html")

@science_bp.route("/ss3_phs",methods = ["GET","POST"])
@login_required
def ss3phs():
    return render_template("phs3.html")

@science_bp.route("/ss3_chm",methods = ["GET","POST"])
@login_required
def ss3chm():
    return render_template("chm3.html")