# FastAPI E-commerce Catalog API

FastAPI REST API for an internal e-commerce product catalog.

This project was built as a backend service for an analytics team. The main goal was to provide a simple API for storing, filtering, and retrieving product catalog data for internal analytical tasks.

Instead of working with scattered files and manual exports, analysts can access structured product data through REST endpoints and use it for reports, dashboards, and internal research.

## Features

- Product CRUD operations
- Filtering by product name, category, and active status
- Limit/offset pagination
- PostgreSQL database
- SQLAlchemy ORM
- Alembic migrations
- Docker Compose setup
- Swagger/OpenAPI documentation
- Unit and API tests with pytest
- Docker smoke tests

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Pydantic
- Docker
- Docker Compose
- Pytest
- HTTPX

## Project Structure

```text
fastapi-ecommerce-catalog-api/
├── alembic/
│   ├── versions/
│   └── env.py
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── main.py
│   └── routers/
│       ├── __init__.py
│       └── products.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_products.py
│   └── test_docker_smoke.py
├── Dockerfile
├── docker-compose.yml
├── docker-compose.test.yml
├── alembic.ini
├── pytest.ini
├── requirements.txt
├── .env.example
└── README.md
```

## API Endpoints

### Products

| Method | Endpoint | Description |
|---|---|---|
| GET | `/products/` | Get product list |
| GET | `/products/{product_id}` | Get product by id |
| POST | `/products/` | Create product |
| PATCH | `/products/{product_id}` | Partially update product |
| DELETE | `/products/{product_id}` | Delete product |

### Filtering and Pagination

`GET /products/` supports query parameters:

| Parameter | Type | Description |
|---|---|---|
| `search` | string | Search by product name |
| `category` | string | Filter by product category |
| `is_active` | boolean | Filter by active status |
| `limit` | integer | Number of products to return |
| `offset` | integer | Number of products to skip |

Example:

```bash
curl "http://127.0.0.1:8000/products/?search=jacket&category=Jackets&limit=20&offset=0"
```

## Example Product Payload

```json
{
  "name": "Techwear Jacket",
  "category": "Jackets",
  "description": "Water-resistant black jacket with multiple pockets",
  "price": 129.99,
  "stock": 12,
  "is_active": true
}
```

## Environment Variables

Create `.env` from `.env.example`:

```env
APP_HOST=0.0.0.0
APP_PORT=8000

DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5432/product_catalog
```

For Docker Compose, the API service uses the internal Docker service name `db`:

```env
DATABASE_URL=postgresql+psycopg2://postgres:postgres@db:5432/product_catalog
```

Docker Compose creates a default network for services, so containers can reach each other by service name. In this project, the API connects to PostgreSQL through `db:5432`.

Do not commit the real `.env` file.

## Run with Docker Compose

Build and start the project:

```bash
docker compose up --build
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

Stop containers:

```bash
docker compose down
```

Stop containers and remove PostgreSQL volume:

```bash
docker compose down -v
```

## Run Locally

Create and activate virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create PostgreSQL database:

```bash
sudo -u postgres psql
```

```sql
CREATE DATABASE product_catalog;
\q
```

Create `.env`:

```env
APP_HOST=0.0.0.0
APP_PORT=8000

DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5432/product_catalog
```

Apply migrations:

```bash
alembic upgrade head
```

Run API:

```bash
uvicorn src.main:app --reload
```

Open Swagger:

```text
http://127.0.0.1:8000/docs
```

## Alembic Migrations

Create a new migration:

```bash
alembic revision --autogenerate -m "migration name"
```

Apply migrations:

```bash
alembic upgrade head
```

Rollback one migration:

```bash
alembic downgrade -1
```

Alembic autogenerate compares the current database schema with SQLAlchemy model metadata and creates candidate migration files. Generated migrations should still be reviewed before applying.

## Testing

Run regular tests:

```bash
pytest -q
```

Run Docker smoke tests:

```bash
RUN_DOCKER_TESTS=1 pytest -m docker -q
```

Regular tests use FastAPI `TestClient`, which allows testing the app without starting a real HTTP server.

Docker smoke tests check that:

- Docker Compose starts successfully
- API responds on the root endpoint
- Swagger documentation is available
- Product creation works through the Dockerized API
- PostgreSQL contains migrated tables

## Manual API Check

Start the project:

```bash
docker compose up --build
```

Check root endpoint:

```bash
curl http://127.0.0.1:8000/
```

Check products endpoint:

```bash
curl http://127.0.0.1:8000/products/
```

Create product:

```bash
curl -X POST "http://127.0.0.1:8000/products/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Techwear Jacket",
    "category": "Jackets",
    "description": "Water-resistant black jacket with multiple pockets",
    "price": 129.99,
    "stock": 12,
    "is_active": true
  }'
```

## Why This Project Exists

This project simulates a real internal backend service for an analytics workflow.

The service was designed for a team of analysts who needed a reliable way to collect, filter, and retrieve product catalog data for internal tasks.

Typical use cases:

- preparing product datasets for reports
- filtering products by category or status
- checking product availability
- using structured API data instead of manual spreadsheets
- connecting internal dashboards or scripts to one backend source

The project is intentionally focused and compact, but it demonstrates a production-oriented backend foundation:

- database models
- schema validation
- REST API design
- filtering and pagination
- migrations
- Dockerized environment
- automated tests
