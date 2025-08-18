# Internal Ticketing System (Minimal Starter)

This is a minimal, production-leaning starter for the internal ticketing system described in our spec.
It includes a FastAPI backend, a placeholder React frontend, Docker files, and seed/script scaffolding.
Upload this whole folder to GitHub (or unzip and commit) and hook it to Render. Configure a Supabase
(Postgres) `DATABASE_URL` for persistence.

## Quick Start (Local, Docker)
```bash
cd docker
docker compose up --build
```
- API: http://localhost:8000/docs
- Frontend (placeholder): http://localhost:3000

## Environment Variables
Create a `.env` (or set on Render):
- `DATABASE_URL=postgresql://<user>:<password>@<host>:5432/<db>`
- `SECRET_KEY=change-me`

## Render
- Service type: **Web Service**
- Build: **Docker**
- Region: match your DB region (e.g., US East)
- Env Vars: `DATABASE_URL`, `SECRET_KEY`

## Supabase
Use Supabase Postgres as your DB (copy the connection string into `DATABASE_URL`).

## Notes
This is the **minimal** skeleton to get you deployed. You can replace/expand the routes, models,
and UI later with the full project.
