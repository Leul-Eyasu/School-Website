# Higa Model Boarding School Website

A Flask-based school website project created by our student group.

## Features

- Home, about, events, and students pages
- Student registration form
- Contact form
- Admin login and dashboard for submitted forms

## Run locally

1. Install Python 3 and create a virtual environment.
2. Install dependencies:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   ```

3. Create your local environment file:

   ```bash
   cp .env.example .env
   ```

4. Edit `.env`. Set a long, random `SECRET_KEY`, and choose new admin credentials.
   Do not commit `.env` to GitHub.
5. Start the app:

   ```bash
   python app.py
   ```

6. Open `http://127.0.0.1:5000` in your browser.

The SQLite database is created locally when the app starts. It is excluded from
the Git repository so submitted personal information is not published.

## Public repository checklist

- Confirm that everyone shown in the student photos agrees to public publication.
- Check that no real student, parent, or contact information is included in the repository.
- Use new admin credentials; never reuse credentials that appeared in an earlier version.
- Keep `.env` and `school.db` out of Git.
- GitHub hosts the source code; it does not automatically run this Flask application.
