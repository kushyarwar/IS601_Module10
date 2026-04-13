# IS601 Module 10 — Secure User Model, Pydantic Validation, Database Testing & Docker Deployment

A FastAPI application with a secure user model (bcrypt password hashing), SQLAlchemy ORM, Pydantic v2 validation, comprehensive testing, and a full CI/CD pipeline.

---

## Features

- **Secure User Model** — `password_hash` stored via bcrypt; plaintext password never persisted
- **Pydantic Schemas** — `UserCreate` (validates email format, requires password), `UserRead` (never exposes hash)
- **PostgreSQL** via SQLAlchemy ORM with unique constraints on `username` and `email`
- **Unit Tests** — hashing functions and schema validation (no database needed)
- **Integration Tests** — API endpoints, uniqueness constraints, invalid email rejection
- **CI/CD** — GitHub Actions runs all tests against a real Postgres container, then builds and pushes the Docker image to Docker Hub

---

## Project Structure

```
.
├── app/
│   ├── auth.py          # hash_password / verify_password (bcrypt)
│   ├── database.py      # SQLAlchemy engine & session
│   ├── main.py          # FastAPI routes
│   ├── models.py        # SQLAlchemy ORM models (User, Calculation)
│   └── schemas.py       # Pydantic schemas (UserCreate, UserRead, …)
├── tests/
│   ├── conftest.py      # Fixtures: engine, db_session, TestClient
│   ├── test_unit.py     # Unit tests (hashing + schema validation)
│   └── test_integration.py  # Integration tests (DB + API)
├── .github/workflows/
│   └── ci.yml           # GitHub Actions: test → build → push → scan
├── docker-compose.yml   # PostgreSQL + FastAPI + pgAdmin
├── Dockerfile
└── requirements.txt
```

---

## Running Tests Locally

### Option A — SQLite (no Docker needed)

```bash
# 1. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run all tests (SQLite is used automatically as the test database)
pytest tests/ -v --cov=app --cov-report=term-missing
```

### Option B — PostgreSQL via Docker (matches CI exactly)

```bash
# 1. Start the database
docker-compose up -d db

# 2. Run tests against Postgres
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/fastapi_db pytest tests/ -v --cov=app --cov-report=term-missing
```

---

## Running the Full App

```bash
docker-compose up --build
```

| Service  | URL                        |
|----------|----------------------------|
| API      | http://localhost:8000       |
| Docs     | http://localhost:8000/docs  |
| pgAdmin  | http://localhost:5050       |

pgAdmin login: `admin@admin.com` / `admin`

---

## Docker Hub

Image: **[kushyarwar/is601-module10](https://hub.docker.com/r/kushyarwar/is601-module10)**

```bash
docker pull kushyarwar/is601-module10:latest
```

---

## Screenshots

### GitHub Actions — Successful Workflow Run
![GitHub Actions Workflow](Screenshots/github%20workflow.png)

### Docker Hub — Image Pushed Successfully
![Docker Hub Deployment](Screenshots/docker.png)

---

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | `/users/` | Create user (hashes password) |
| GET | `/users/` | List all users |
| GET | `/users/{id}` | Get user by ID |
| DELETE | `/users/{id}` | Delete user |
| POST | `/calculations/` | Create calculation |
| GET | `/calculations/` | List calculations |
| GET | `/calculations/{id}` | Get calculation |
| PUT | `/calculations/{id}` | Update calculation result |
| DELETE | `/calculations/{id}` | Delete calculation |
| GET | `/calculations/join/all` | Calculations with usernames |
| GET | `/health` | Health check |
