"""
Flask dashboard blueprint.
Renders the HTML dashboard and exposes simple API endpoints.
"""

from flask import Blueprint, render_template, jsonify

dashboard = Blueprint(
    "dashboard",
    __name__,
    template_folder="templates",
    static_folder="static"
)


@dashboard.route("/")
def index():
    """Render the dashboard homepage."""
    return render_template("index.html")


@dashboard.route("/api/health")
def health():
    """Return API health check."""
    return jsonify({"status": "ok"})
