# Word App (full-stack)

Backend: Flask (Python). Frontend: HTML, CSS, JS.

## Structure

- `app.py` — Flask app, `hello()`, routes for `/` and `/api/hello`
- `config.py` — Settings (host, port, debug)
- `requirements.txt` — Flask
- `templates/index.html` — Main page
- `static/css/style.css` — Styles
- `static/js/app.js` — Fetches `/api/hello` and shows greeting

## Run

```bash
pip install -r requirements.txt
python app.py
```

Open http://localhost:5000

## Task: Word Frequency Analyzer

Add a `word_frequency(text)` function (and optionally an API + UI). Requirements: parsing, dictionaries, sorting, edge cases (empty, whitespace, single word). Callable as `app.word_frequency(text)`.
