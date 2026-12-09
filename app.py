"""
Avero Café Chair Catalogue — Flask application.

Run:
    python -m pip install -r requirements.txt
    python app.py

Then open http://127.0.0.1:5000
"""
from pathlib import Path

from flask import Flask, abort, jsonify, send_from_directory

BASE_DIR = Path(__file__).resolve().parent
TEMPLATE_DIR = BASE_DIR / "templates"

app = Flask(__name__, static_folder="static")
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 0


@app.get("/")
def index():
    """Serve the original, self-contained catalogue page."""
    return send_from_directory(TEMPLATE_DIR, "index.html")


@app.get("/health")
def health():
    """Simple endpoint to confirm that the Flask server is running."""
    return jsonify(status="ok", application="Avero Chair Catalogue")


@app.errorhandler(404)
def not_found(_error):
    return (
        "<!doctype html><html lang='en'><meta charset='utf-8'>"
        "<title>Not found — Avero</title>"
        "<body style='font:16px system-ui;padding:3rem;background:#150e0b;color:#fff3e6'>"
        "<h1>Page not found</h1><p><a style='color:#ff8a3d' href='/'>Return to the Avero catalogue</a></p>"
        "</body></html>",
        404,
    )


if __name__ == "__main__":
    # Debug is disabled by default for safer use beyond local development.
    app.run(host="127.0.0.1", port=5000, debug=False)
