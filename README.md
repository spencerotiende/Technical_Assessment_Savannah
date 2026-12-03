# Sample Task API

A small FastAPI service backed by PostgreSQL. It exists as the deployable
workload for the rest of the DevOps assessment (containerization, cloud VM,
IaC, CI/CD, monitoring).

## Schema

- `users` (id, email unique, name, created_at)
- `tasks` (id, user_id -> users.id ON DELETE CASCADE, title, done, created_at)

One user has many tasks.

## Endpoints

| Method | Path                    | Purpose                                  |
|--------|-------------------------|------------------------------------------|
| GET    | `/`                     | Landing response                         |
| GET    | `/health`               | App up + database reachable (503 if not) |
| GET    | `/metrics`              | Prometheus metrics                       |
| POST   | `/users`                | Create a user (409 on duplicate email)   |
| GET    | `/users`                | List users                               |
| POST   | `/users/{id}/tasks`     | Create a task for a user                 |
| GET    | `/users/{id}/tasks`     | List a user's tasks                      |

Interactive docs are served at `/docs`.

## Run locally

```bash
cp .env.example .env          # then set a real password in .env
docker compose up -d db       # local Postgres on 127.0.0.1:5432
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```

Tables are created at startup. Credentials come only from environment
variables; `.env` is gitignored and `.env.example` documents what is needed.
