from flask import Flask, request, redirect, url_for, render_template

app = Flask(__name__)

@app.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "GET":
        return render_template("login.html")
    else:
        username = request.form.get("username")
        password = request.form.get("password")
        return redirect(url_for("user", usr=username))

@app.route("/user/<usr>")
def user(usr):
    return f"<h1>Hello </h1>"

if __name__ == "__main__":
    app.run(debug=True)
