"""Full-stack app: backend API and frontend."""
import os

from flask import Flask, render_template, request, jsonify

app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates",
    static_url_path="",
)


def hello():
    """Return a greeting string. Used by existing tasks and tests."""
    return "hello world"


@app.route("/")
def index():
    """Serve the main page."""
    return render_template("index.html")


@app.route("/api/hello")
def api_hello():
    """API endpoint that returns the greeting (observable behavior for tests)."""
    return jsonify({"message": hello()})


if __name__ == "__main__":
    from config import HOST, PORT, DEBUG
    app.run(host=HOST, port=PORT, debug=DEBUG)
