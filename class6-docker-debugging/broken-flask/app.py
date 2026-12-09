from pathlib import Path
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Hello from Flask inside Docker!"

# Write a startup log to reproduce the permission issue in the lecture.
if __name__ == "__main__":
    log_dir = Path(__file__).resolve().parent / "logs"
    log_dir.mkdir(exist_ok=True)
    with (log_dir / "app.log").open("a", encoding="utf-8") as log:
        log.write("Flask application starting\n")

    app.run(host="127.0.0.1", port=5000)
