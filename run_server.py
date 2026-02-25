"""
ATICE Dashboard Server
Run with:
    python run_server.py
"""

from flask import Flask
from src.dashboard.views import dashboard

app = Flask(__name__)
app.register_blueprint(dashboard, url_prefix="")

@app.route("/api/ping")
def ping():
    return {"message": "pong"}

if __name__ == "__main__":
    # Enable debug for development
    app.run(host="0.0.0.0", port=5000, debug=True)
