# PMG Marketing AI Task System

Backend stack for a marketing-focused AI task system:

- Python + FastAPI
- OpenAI API integration
- PostgreSQL for persistent data
- Redis for caching and queue-ready infrastructure
- Docker Compose for local development
- GitHub Actions for CI
- Prometheus + Grafana for monitoring
- Kubernetes manifests as a later deployment starting point

## FastAPI or Django?

Use **FastAPI** for this project if the main product is an API-first AI service: campaign assistants, task automation, marketing content generation, integrations, and dashboards built by a separate frontend.

Use **Django** if PMG needs built-in admin screens, user management, CMS-style workflows, and database-heavy back-office operations from day one.

Recommended path for this stack: **FastAPI now, Django only if admin/CMS workflows become central**.

## Local Setup

1. Copy environment values:

```bash
cp .env.example .env
```

2. Add your OpenAI API key in `.env`.

3. Start the stack:

```bash
docker compose up --build
```

4. Open:

- API: http://localhost:8000
- API docs: http://localhost:8000/docs
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000

Default Grafana login is `admin` / `admin`.

## Development

Install dependencies locally:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Run the API:

```bash
uvicorn app.main:app --reload
```

Run tests:

```bash
pytest
```

