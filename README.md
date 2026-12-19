# Job Application Tracker

Track internship/job applications on a Kanban board, get deadline reminders, and update statuses
automatically from forwarded emails.

**Stack:** Next.js (TypeScript) - FastAPI - PostgreSQL - Docker Compose - GitHub Actions

## Quick start

    cp .env.example .env
    docker compose up --build
    make migrate          # after the first migration exists (M2)

- Frontend: http://localhost:3000
- API + docs: http://localhost:8000/docs
- Dev mailbox: http://localhost:8025

## Project layout

    backend/    FastAPI app (app/api, app/core, app/db, app/schemas, app/services), Alembic, tests
    frontend/   Next.js app
    docs/       DATABASE.md (ERD), MILESTONES.md
    .github/    CI (lint, migrations, tests, build) and image release workflows

See `docs/MILESTONES.md` for the roadmap and `docs/DATABASE.md` for the schema.
