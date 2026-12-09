# Quick Note Application

A one-page note application built with **Flask** and **SQLite** that persists notes across server restarts and updates the UI dynamically without full page reloads.

## Project Structure

```text
quick_note_app/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Setup Steps

1. **Clone or extract the repository** and open a terminal in the project folder:
   ```bash
   cd quick_note_app
   ```

2. **Create and activate a virtual environment** (recommended):
   ```bash
   python -m venv .venv
   # On macOS/Linux:
   source .venv/bin/activate
   # On Windows:
   .venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   *(Or install Flask directly with `pip install flask`.)*

## Run Steps

1. **Start the Flask server**:
   ```bash
   python app.py
   ```

2. **Open the app in your browser**:
   Visit `http://127.0.0.1:5000`.

3. **Use the app**:
   - Type a note into the text box and click **Save**.
   - Saved notes appear immediately at the top (newest first) without reloading the page.
   - Stop and restart `python app.py` to verify notes remain stored in `notes.db`.

## API Endpoints

- `GET /notes` — Returns all saved notes ordered newest first (`id DESC`) as JSON.
- `POST /notes` — Validates non-empty `text` on the server, inserts the note into SQLite (`notes` table with `id`, `text`, `created_at`), and returns HTTP `201` with the created note (or HTTP `400` if empty/invalid).

## Screenshot

Add a screenshot of the running application here (for example, `screenshot.png`) before publishing to GitHub:

```markdown
![Quick Note Application Screenshot](screenshot.png)
```
