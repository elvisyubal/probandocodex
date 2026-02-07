# Descargador Multimedia

Aplicación sencilla en Flask para descargar videos o audio desde YouTube, Facebook y TikTok en diversos formatos.

## Requisitos

- Python 3.10+
- `pip`

## Instalación

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Uso

```bash
python app.py
```

Luego abre `http://localhost:5000` y pega la URL del video.

> Nota: La disponibilidad de formatos depende del contenido y la plataforma.

## Vista previa rápida

Si aún no tienes dependencias instaladas, puedes abrir la interfaz estática para ver el flujo:

```bash
python -m http.server 8000
```

Luego visita `http://localhost:8000/preview.html`.
