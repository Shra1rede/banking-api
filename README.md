# Banking API
Read-only fictional banking backend for the Agentic AI demo. MCP and the AI agent are separate repositories.

## Setup (Windows PowerShell)
Use Python 3.12 and an active virtual environment. Run `python -m pip install -r requirements.txt`.
Copy `.env.example` to `.env` and set your local MySQL credentials. In MySQL Workbench execute `sql/schema.sql`, then `sql/seed_data.sql`. Start from the repository root:

```powershell
python -m uvicorn app.main:app --port 8002 --reload
```
Swagger: http://localhost:8002/docs

## Endpoints
- GET /health (liveness only)
- GET /api/v1/customers/1001
- GET /api/v1/customers/1001/loans
- GET /api/v1/loans/501
- GET /api/v1/loans/501/payments

Controller -> Service -> Repository -> SQLAlchemy -> MySQL.
Async endpoints await SQLAlchemy AsyncSession operations using asyncmy. Each request has its own session; do not share sessions across concurrent tasks. Sessions are request-scoped. Monetary values use Decimal and serialize as JSON strings.

## Tests
`python -m pytest -q` uses an isolated asynchronous SQLite database, not MySQL.

## Limitations
Local demo only. No authentication or customer-level authorization; do not expose to the internet or use real customer data. MySQL must be running separately. Never commit .env. No MCP or LLM dependencies in this service.

## Upgrade from synchronous version
Extract this ZIP into the existing repository root, replacing matching files. This upgrade archive intentionally omits .env, .env.example and sql/ to preserve your existing credentials and expanded seed data. Install requirements again. No database migration is needed.
