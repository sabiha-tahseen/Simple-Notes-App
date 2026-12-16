# Simple Notes App

A one-page note-taking app built with Python, Flask, SQLite, HTML, CSS, and JavaScript.

## Features

- Save notes using `POST /notes`.
- Retrieve notes as JSON using `GET /notes`.
- Display newest notes first without reloading the page.
- Reject empty or whitespace-only notes on the server.
- Store notes in SQLite so they remain after the Flask server restarts.

## Project structure

```text
Simple-Notes-App/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── screenshots/
    └── (add your app screenshot here)
```

The `notes.db` database file is created automatically the first time the app runs.

## Requirements

- Python 3.9 or newer
- pip

## Setup and run

### Windows

1. Open a terminal in this project folder.
2. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

3. Activate it:

   ```bash
   venv\Scripts\activate
   ```

4. Install Flask:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the app:

   ```bash
   python app.py
   ```

6. Open <http://127.0.0.1:5000> in your browser.

### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open <http://127.0.0.1:5000> in your browser.

## API endpoints

- `POST /notes` — expects JSON such as `{"text": "My first note"}`. Returns HTTP 201 when saved and HTTP 400 for an empty note.
- `GET /notes` — returns all notes as a JSON array, newest first.

## Test the requirements

1. Save a few notes.
2. Stop the server with `Ctrl+C`, run `python app.py` again, and confirm the notes are still displayed.
3. Submit an empty or whitespace-only note. The server should return HTTP 400 with `{"error": "Note cannot be empty"}`.
4. Save a note and confirm it appears without manually refreshing the page.

## Screenshot

After running the app, take a screenshot showing the page with saved notes. Save it as `screenshots/notes-app.png`, then add it to this README with:

```markdown
![Notes App Screenshot](screenshots/notes-app.png)
```


## GitHub

Create a **public** GitHub repository, then follow GitHub's instructions to push this project. Do not upload the `venv` folder.
