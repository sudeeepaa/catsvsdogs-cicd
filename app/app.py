import os
from flask import Flask, jsonify, abort, redirect, url_for, render_template_string

app = Flask(__name__)

APP_VERSION = "2.0"
GIT_SHA = os.environ.get("GIT_SHA", "local")[:7]

votes = {"cats": 0, "dogs": 0}

PAGE = """
<!doctype html>
<html>
<head>
  <title>Cats vs Dogs</title>
  <style>
    body { font-family: Arial, sans-serif; text-align: center; margin-top: 60px; }
    button { width: 220px; padding: 18px; margin: 10px; font-size: 20px; border: none; color: white; cursor: pointer; }
    .cats { background: #1aa3ff; }
    .dogs { background: #00cccc; }
    .small { color: #666; font-size: 14px; margin-top: 40px; }
  </style>
</head>
<body>
  <h1>Cats vs Dogs! (v{{ version }})</h1>
  <form method="post" action="/vote/cats"><button class="cats">CATS ({{ votes.cats }})</button></form>
  <form method="post" action="/vote/dogs"><button class="dogs">DOGS ({{ votes.dogs }})</button></form>
  <p class="small">Build: {{ sha }}</p>
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(PAGE, version=APP_VERSION, votes=votes, sha=GIT_SHA)


@app.route("/vote/<choice>", methods=["POST"])
def vote(choice):
    if choice not in votes:
        abort(404)
    votes[choice] += 1
    return redirect(url_for("index"))


@app.route("/api/votes")
def api_votes():
    return jsonify(votes)


@app.route("/health")
def health():
    return jsonify(status="ok", version=APP_VERSION, build=GIT_SHA)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
