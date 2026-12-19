up:        ; docker compose up --build
down:      ; docker compose down
migrate:   ; docker compose exec backend alembic upgrade head
revision:  ; docker compose exec backend alembic revision --autogenerate -m "$(m)"
test:      ; docker compose exec backend pytest -q
lint:      ; docker compose exec backend ruff check .
