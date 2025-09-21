from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/hello/<name>")
def hello_world(name):
    return f"Hello World {name}"

@app.route("/webpage")
def display_webpage():
    return render_template("index.html")

@app.route("/loginpage")
def loginpage():
    return render_template("login.html")

@app.route("/add_user",methods=["POST"])
def add_user():
    name=request.form.get("nm")
    print(name)
    return name



if __name__=="__main__":
    app.run()
