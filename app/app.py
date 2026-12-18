from flask import Flask, jsonify
import os

app = Flask(__name__)
VERSION = os.getenv("APP_VERSION", "development")


@app.route("/")
def home():
    return f"""
    <html>
    <head><title>DevOps CD Application</title></head>
    <body>
        <h1>DEVOPS CD APPLICATION</h1>
        <h2>Version: {VERSION}</h2>
        <p>Status: RUNNING</p>
        <p>Deployment: SUCCESS</p>
    </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify({
        "application": "DevOps CD Application",
        "status": "healthy",
        "version": VERSION
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)