# Milestones

Each milestone ends with something that runs, is tested and is merged to `main` through a PR.

## M1 - Foundations (about 2-3 days)
- [ ] Repo on GitHub, branch protection, PR template
- [ ] `docker compose up` starts db + backend + frontend + mailpit
- [ ] `GET /health` + first pytest, CI green (lint, tests, build)
- [ ] Next.js app generated in `frontend/` and showing the health status
**Done when:** a fresh clone runs with one command and CI is green.

## M2 - Auth + data model (about 4-5 days)
- [ ] First Alembic migration from `models.py` (`make revision m="init"`)
- [ ] `POST /auth/register`, `/auth/login` (argon2 hashing, JWT), `GET /auth/me`
- [ ] `get_current_user` dependency; login/register pages in the frontend
- [ ] Tests: auth happy path, wrong password, duplicate email
**Done when:** a user can register, log in and see a protected page.

## M3 - Applications CRUD (about 1 week)
- [ ] Routers for companies and applications (pagination, filters by status/company, search)
- [ ] Status change writes an `application_events` row
- [ ] Ownership checks (a user can never read another user's data) with tests
- [ ] Frontend: list view, create/edit form, detail page with timeline
**Done when:** you can track your real applications in it.

## M4 - Kanban board (about 1 week)
- [ ] Board grouped by status with dnd-kit
- [ ] `PATCH /applications/{id}/move` (new status + position) in one transaction
- [ ] Optimistic UI with rollback on error
**Done when:** dragging a card persists status, order and history.

## M5 - Deadlines and reminders (about 1 week)
- [ ] CRUD for reminders; automatic reminder when a deadline is set
- [ ] Scheduler job (APScheduler) sending emails via SMTP (mailpit in dev)
- [ ] "Due soon" widget, and a "ghosted" suggestion after N days without news
**Done when:** a reminder email arrives in mailpit at the right time.

## M6 - Email parsing (about 1-2 weeks)
- [ ] Inbound endpoint/webhook (e.g. Mailgun or Postmark inbound) or IMAP polling
- [ ] Parser v1: keyword/regex rules (rejection, interview invitation, offer) + company matching
- [ ] Store `email_messages` with `detected_status` and `confidence`; auto-apply above a threshold, else ask the user to confirm
- [ ] Tests on a fixture set of real-looking French and English emails
**Done when:** forwarding a rejection email moves the card automatically.

## M7 - Polish and deployment (about 1 week)
- [ ] Stats page (funnel, applications per week, response rate)
- [ ] Deploy (VPS, Render or Fly.io) with HTTPS, secrets, backups
- [ ] README with architecture diagram, screenshots, live demo link, and a short "technical decisions" section
- [ ] Optional: demo account with seeded data, CSV export
