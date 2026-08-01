Quick start (local)

1. Copy files into a folder and create a python venv:
   python -m venv .venv
   source .venv/bin/activate

2. Install:
   pip install -r requirements.txt

3. Start dependencies with Docker Compose:
   docker-compose up -d

4. Copy .env.example to .env and adjust if needed.

5. Run the app:
   uvicorn app.main:app --reload

6. Start a Celery worker (in another terminal, with venv active):
   celery -A app.celery_app.celery_app worker --loglevel=info

Notes:
- The web app serves HTML pages (templates) and APIs from the same process — no separate frontend.
- Integrate email sending in tasks.py (SMTP or an API like SendGrid/Mailgun).
- Add proper production config for DB pooling, migrations (Alembic), secrets, and HTTPS.
