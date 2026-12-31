# Multi-Source Lead Aggregation System Using Python

Python backend system that simulates a real-world lead management and routing pipeline used by marketing and sales teams. The system collects leads from multiple sources such as Facebook Ads, Google Ads, web forms, and email campaigns via secure webhook endpoints, then performs SHA256-based deduplication, automatic tagging, and rule-based lead routing. I built the backend using FastAPI, Flask, SQLAlchemy, and SQLite, with a modular architecture designed for scalability and maintainability. The platform also includes a real-time analytics dashboard built with Jinja2, Tailwind CSS, and Chart.js to track KPIs, lead sources, and trends. It automatically sends email notifications through Gmail SMTP to the assigned team whenever a new lead is accepted. This project demonstrates my experience in API development, webhook integrations, backend automation, database design, and production-style system architecture.

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python |
| Backend | Flask, FastAPI, Pydantic |
| Data | SQLAlchemy ORM |
| Frontend | Jinja2 templates, Chart.js |
| Integrations | Webhooks, SMTP email |
| Deployment | Vercel |

## Architecture

```mermaid
flowchart LR
  S[Facebook, Google, forms, email] -->|webhook + token| I[Normalise]
  I --> D[Duplicate check] --> T[Tagging] --> R[Routing rules]
  R --> DB[(Database)]
  R --> N[Email notification]
  DB --> UI[Dashboard and API]
```

## Components

| Part | What it does |
|---|---|
| `app/api` | Webhook, lead and statistics routes |
| `app/core` | Duplicate check, tagging, routing, notifications |
| `app/services` | Payload normalisation |
| `app/simulator` | Generates sample leads (off by default) |
| `app/flask_main.py` | Flask entry point |
| `app/main.py` | FastAPI entry point |

## Run it

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env           # then fill in the values
python seed.py                  # optional sample leads
uvicorn app.main:app
```

## Access

Every page and endpoint needs a username and password. Set them in `.env` (or your host's environment settings), never in the code:

```
APP_USERS=name1:a-long-password,name2:another-long-password
```

If `APP_USERS` is empty, nobody can sign in. Use HTTPS when deployed.

Webhooks use the `X-Secret-Token` header instead, matching `SECRET_TOKEN`.
