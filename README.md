# Sample Task API

A lightweight REST API built with **FastAPI** and **PostgreSQL**. It serves as the deployable workload for a DevOps assessment covering containerization, cloud VM deployment, Infrastructure as Code (IaC), CI/CD, and monitoring.

## Features

- RESTful API built with FastAPI.
- PostgreSQL database integration.
- User and task management.
- Application and database health checks.
- Prometheus metrics endpoint.
- Interactive API documentation.
- Environment-based database configuration.
- Docker Compose support for local development.

## Database Schema

The application uses two relational tables:

**Users**

- `id` – User identifier.
- `email` – Unique email address.
- `name` – User's name.
- `created_at` – Record creation timestamp.

**Tasks**

- `id` – Task identifier.
- `user_id` – Foreign key referencing `users.id`.
- `title` – Task title.
- `done` – Task completion status.
- `created_at` – Record creation timestamp.

**Relationship:** One user can have multiple tasks. Each task belongs to one user. Deleting a user automatically deletes their associated tasks through `ON DELETE CASCADE`.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Returns the landing response |
| GET | `/health` | Checks application and database availability |
| GET | `/metrics` | Exposes Prometheus metrics |
| POST | `/users` | Creates a user |
| GET | `/users` | Lists all users |
| POST | `/users/{id}/tasks` | Creates a task for a user |
| GET | `/users/{id}/tasks` | Lists a user's tasks |

### API Behaviour

- Creating a user with an existing email returns `409 Conflict`.
- The health endpoint returns `503 Service Unavailable` if the database is unreachable.
- Interactive API documentation is available at `/docs`.

## Prerequisites

- Python
- Docker
- Docker Compose

## Local Development Setup

### 1. Clone the repository

```bash
git clone <REPOSITORY_URL>
cd sample-task-api
```

### 2. Configure environment variables

Create a local environment file:

```bash
cp .env.example .env
```

Update `.env` with the required database configuration and a real password.

### 3. Start PostgreSQL

```bash
docker compose up -d db
```

PostgreSQL is exposed locally at `127.0.0.1:5432`.

### 4. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Start the API

```bash
uvicorn app.main:app --reload --port 8001
```

The API will be available at:

```text
http://localhost:8001
```

Database tables are created automatically when the application starts.

## Verification

Once the application is running, the following endpoints can be used to verify functionality:

| Resource | URL |
|---|---|
| Landing response | `http://localhost:8001/` |
| Health check | `http://localhost:8001/health` |
| Prometheus metrics | `http://localhost:8001/metrics` |
| Interactive API documentation | `http://localhost:8001/docs` |

Check application health from the terminal:

```bash
curl http://localhost:8001/health
```

## Cloud Deployment

The API is also deployed to an **Azure Linux Virtual Machine** as part of the DevOps assessment.

The deployment uses:

- Docker and Docker Compose to run the application and PostgreSQL.
- Azure Blob Storage to store deployment artifacts.
- GitHub Actions to automate testing, image building, and deployment.
- Azure Managed Identity and GitHub OIDC for authentication.
- Prometheus for application monitoring and alerting.

Deployment configuration and automation are maintained in the repository.

## Monitoring

The application exposes a Prometheus metrics endpoint at:

```text
/metrics
```

The `/health` endpoint checks both application availability and database connectivity.

## Configuration and Security

- Database credentials are supplied through environment variables.
- `.env` is gitignored and must not be committed.
- `.env.example` documents the required environment variables.
- Secrets and private keys should be kept out of source control.
- Database tables are created automatically at application startup.

