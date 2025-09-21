from flask import Flask, render_template

app = Flask(__name__)

@app.route("/hello/<name>")
def hello_world(name):
    return f"Hello World {name}"

@app.route("/webpage")
def display_webpage():
    return render_template("index.html")

if __name__=="__main__":
    app.run()
