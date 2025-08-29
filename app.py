import os
from flask import Flask, render_template
from dotenv import load_dotenv

# .env yükle
load_dotenv()

def create_app():
    app = Flask(__name__, template_folder="templates", static_folder="static")

    # temel güvenlik anahtarı
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-key")

    # health
    @app.get("/health")
    def health():
        return {"ok": True}

    # ana sayfa (placeholder)
    @app.get("/")
    def index():
        return render_template("index.html")

    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
