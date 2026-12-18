"""Tempo — расчёт времени задержки по темпу композиции."""
from flask import Flask, render_template, request

app = Flask(__name__)
VERSION = "1.0"


@app.get("/")
def index():
    bpm = request.args.get("bpm", type=int) if "bpm" in request.args else 120
    if bpm is None or not 20 <= bpm <= 400:
        return "Введите целое число от 20 до 400 BPM.", 400
    quarter = 60_000 / bpm
    return render_template("index.html", bpm=bpm, quarter=quarter, version=VERSION)


@app.get("/health")
def health():
    return {"status": "ok", "version": VERSION}


if __name__ == "__main__":
    app.run(port=5050)
