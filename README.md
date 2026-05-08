# Python Data Pipeline Example

A data pipeline with 3 Docker services:

- **Flask Mock Server** (port 5000) — serves customer data from a JSON file
- **FastAPI Pipeline Service** (port 8000) — ingests Flask data into PostgreSQL
- **PostgreSQL** (port 5432) — data storage

## Flow

```
Flask (JSON) → FastAPI (Ingest) → PostgreSQL → API Response
```

## Prerequisites

- Docker Desktop (running)
- docker-compose

## Running the Services

```bash
docker-compose up -d
```

## Testing

```bash
# Health checks
curl http://localhost:5000/api/health
curl http://localhost:8000/api/health

# Flask: paginated customers
curl "http://localhost:5000/api/customers?page=1&limit=5"

# Flask: single customer
curl http://localhost:5000/api/customers/CUST001

# Ingest data from Flask into PostgreSQL
curl -X POST http://localhost:8000/api/ingest

# FastAPI: paginated customers from DB
curl "http://localhost:8000/api/customers?page=1&limit=5"

# FastAPI: single customer from DB
curl http://localhost:8000/api/customers/CUST001
```

## Project Structure

```
.
├── docker-compose.yml
├── README.md
├── mock-server/
│   ├── app.py
│   ├── data/customers.json
│   ├── Dockerfile
│   └── requirements.txt
└── pipeline-service/
    ├── main.py
    ├── models/customer.py
    ├── services/ingestion.py
    ├── database.py
    ├── Dockerfile
    └── requirements.txt
```

## API Reference

### Flask Mock Server (port 5000)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check |
| GET | `/api/customers?page=1&limit=10` | Paginated customer list |
| GET | `/api/customers/{id}` | Single customer |

### FastAPI Pipeline Service (port 8000)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check |
| POST | `/api/ingest` | Fetch all from Flask and upsert to DB |
| GET | `/api/customers?page=1&limit=10` | Paginated customers from DB |
| GET | `/api/customers/{id}` | Single customer from DB |
