# VNE Backend Service

**Project:** API for the product catalog of the VNE techwear online store.

This repository contains a simple FastAPI backend project. The service provides CRUD endpoints for a product catalog, stores data in SQLite, and is intended to be consumed by a Next.js frontend via a REST API.

## 📁 Project structure

```
README.MD
requirements.txt
src/
  ├── __init__.py
  ├── db.py            # sqlite helper functions
  ├── main.py          # FastAPI application
  └── database.db      # sqlite database (created automatically)

tests/
  └── test_main.py     # basic unit tests
```

## 🚀 Quick start

### Local setup

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the server:
   ```bash
   uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
   ```
4. Open `http://localhost:8000/docs` to view auto-generated Swagger documentation.

## 🔧 API Endpoints

All responses are JSON.

| Method | Path | Description | Query params | Returns |
|--------|------|-------------|--------------|---------|
| GET    | `/products` | List all products | `name` (optional), `category` (optional) | `[ {id, name, price, category}, ... ]` |
| GET    | `/products/{id}` | Single product info | — | `{id, name, description?, price, category, sizes?}` |
| POST   | `/products` | Add new product | JSON `{name, price, category}` | Success message |
| DELETE | `/products/{id}` | Remove product by id | — | Success message |

### Search

`name` and `category` parameters can be combined. Example:
```
GET /products?category=clothing
```

### Validation

When creating a product, `name`, `price` and `category` are required. Invalid requests return
`422 Unprocessable Entity` with an error description.

## ✅ Testing

A sample test for the product list endpoint is located in `tests/`.

Run:
```bash
pytest -q
```

## 📝 Usage examples

Add a product:
```bash
curl -X POST http://localhost:8000/products \
  -H "Content-Type: application/json" \
  -d '{"name":"New Jacket","price":199.99,"category":"clothing"}'
```

Get list:
```bash
curl http://localhost:8000/products
```

Delete:
```bash
curl -X DELETE http://localhost:8000/products/1
```

## 📦 Dependencies

See `requirements.txt`. Key packages:
- FastAPI
- Uvicorn
- pytest (for tests)

## 🔚 Notes

- The SQLite database is created automatically on startup.
- No authentication is implemented per assignment requirements.
- Product model can be extended with `description`, `sizes`, etc.

