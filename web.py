from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)
@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

@app.route("/besss")
def hello():
    name = request.args.get("name", "woyyyy")
    return f"Hello, {escape(name)}!"