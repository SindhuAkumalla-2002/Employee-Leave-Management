# Employee Leave Management System

A small Flask and SQLite demonstration application for DevOps practice.

## Run locally

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://localhost:8000. Health endpoint: `/health`. Version endpoint: `/version`.

This is a learning application, not a production HR system. It has no authentication or authorization and uses Flask's development server. Do not enter real employee data or expose it publicly.
