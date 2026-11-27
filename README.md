# Simple JWT API

A compact REST API for account authentication and personal item management, built by Tanisa Naskar with FastAPI, SQLAlchemy, and SQLite.

## Features

- User registration and bearer-token login
- BCrypt password hashing
- Signed JWT access tokens with unique token IDs
- Authenticated user and item CRUD operations
- Ownership enforcement for item access
- SQLite persistence with configurable database URLs
- Swagger UI and ReDoc API documentation
- Docker and Docker Compose support

## Requirements

- Python 3.12 or Docker
- SQLite included with Python

## Local setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```

The API is available at `http://127.0.0.1:8000`. Open `http://127.0.0.1:8000/docs` for Swagger UI or `http://127.0.0.1:8000/redoc` for ReDoc.

## Docker

```bash
docker compose up --build
```

Stop the stack with `docker compose down`. Database data is stored in the `sqlite_data` Docker volume.

## Configuration

Copy `.env.example` to `.env` and replace the development secret in production.

| Variable | Default | Purpose |
|---|---|---|
| `APP_NAME` | `Simple JWT API` | API name shown in OpenAPI |
| `APP_VERSION` | `1.1.0` | API version |
| `DEBUG` | `false` | Development mode flag |
| `CORS_ORIGINS` | Localhost ports 3000 | Allowed browser origins |
| `DATABASE_URL` | `sqlite:///./app.db` | SQLAlchemy database URL |
| `SECRET_KEY` | Development placeholder | JWT signing key |
| `ALGORITHM` | `HS256` | JWT signing algorithm |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | `30` | Access-token lifetime |

Generate a signing key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

## API overview

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Health check |
| `POST` | `/token` | Sign in and receive a JWT |
| `POST` | `/users` | Register a user |
| `GET` | `/users/me` | Fetch the authenticated user |
| `PUT` | `/users/me` | Update the authenticated user |
| `DELETE` | `/users/me` | Delete the authenticated user |
| `GET` | `/users` | List users with pagination |
| `GET` | `/users/{user_id}` | Fetch a user |
| `POST` | `/items` | Create an item |
| `GET` | `/items` | List owned items |
| `GET` | `/items/{item_id}` | Fetch an owned item |
| `PUT` | `/items/{item_id}` | Update an owned item |
| `DELETE` | `/items/{item_id}` | Delete an owned item |

Protected routes accept `Authorization: Bearer <token>`.

## Example workflow

Register a user:

```bash
curl -X POST "http://127.0.0.1:8000/users" ^
  -H "Content-Type: application/json" ^
  -d "{\"username\":\"tanisa\",\"email\":\"tanisa@example.com\",\"password\":\"change-me\"}"
```

Sign in:

```bash
curl -X POST "http://127.0.0.1:8000/token" ^
  -H "Content-Type: application/x-www-form-urlencoded" ^
  -d "username=tanisa&password=change-me"
```

Create an item:

```bash
curl -X POST "http://127.0.0.1:8000/items" ^
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" ^
  -H "Content-Type: application/json" ^
  -d "{\"title\":\"First item\",\"description\":\"Created with Simple JWT API\",\"is_public\":true}"
```

## Security notes

- Always set a strong `SECRET_KEY` outside development.
- Store secrets in environment variables or a secret manager, never in source control.
- Apply HTTPS and a restrictive CORS policy in production.
- Use a dedicated database for production deployments.

## Project

- Author: Tanisa Naskar
- GitHub: https://github.com/Tanisaafk
- Repository: https://github.com/Tanisaafk/simple-jwt-api
