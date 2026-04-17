from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def hello():
    return "<h1>Hello from Azure CI/CD!</h1><p>Version 1.0</p>"

@app.route("/health")
def health():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    # Azure App Service provides the PORT via env var
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port)