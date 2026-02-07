from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
from pathlib import Path

from flask import Flask, flash, redirect, render_template, request, send_file, url_for


app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret")

SUPPORTED_FORMATS = {
    "best": "Mejor calidad (video+audio)",
    "mp4": "MP4 (video) ",
    "mp3": "MP3 (audio)",
    "webm": "WEBM (video)",
    "m4a": "M4A (audio)",
}


@app.route("/")
def index() -> str:
    return render_template("index.html", formats=SUPPORTED_FORMATS)


@app.post("/download")
def download():
    url = request.form.get("url", "").strip()
    format_key = request.form.get("format", "best")

    if not url:
        flash("Ingresa una URL válida.")
        return redirect(url_for("index"))

    if format_key not in SUPPORTED_FORMATS:
        flash("Selecciona un formato válido.")
        return redirect(url_for("index"))

    temp_dir = tempfile.mkdtemp(prefix="media_dl_")
    output_template = str(Path(temp_dir) / "download.%(ext)s")

    try:
        command = build_command(url, format_key, output_template)
        result = subprocess.run(command, capture_output=True, text=True, check=False)

        if result.returncode != 0:
            flash("No se pudo descargar el contenido. Revisa la URL o intenta otro formato.")
            flash(result.stderr.strip() or "Error desconocido")
            return redirect(url_for("index"))

        downloaded_file = find_downloaded_file(temp_dir)
        if not downloaded_file:
            flash("No se encontró el archivo descargado.")
            return redirect(url_for("index"))

        return send_file(
            downloaded_file,
            as_attachment=True,
            download_name=downloaded_file.name,
        )
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)


def build_command(url: str, format_key: str, output_template: str) -> list[str]:
    base_command = ["yt-dlp", "--no-playlist", "-o", output_template, url]

    if format_key == "best":
        return base_command

    if format_key in {"mp3", "m4a"}:
        return base_command + [
            "-x",
            "--audio-format",
            format_key,
            "--audio-quality",
            "0",
        ]

    return base_command + ["-f", format_key]


def find_downloaded_file(directory: str) -> Path | None:
    files = [Path(directory) / filename for filename in os.listdir(directory)]
    for file_path in files:
        if file_path.is_file():
            return file_path
    return None


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
