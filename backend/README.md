# Matrix Backend

The backend service for Matrix is built with FastAPI, SQLAlchemy, and PostgreSQL. It supports JWT authentication, OAuth integration, RBAC, and modular REST APIs for products, blogs, careers, and analytics.

## Run Locally

1. Copy `.env.example` to `.env`.
2. Start services with Docker Compose:
   ```bash
   docker compose up --build
   ```

## Development

- API root: `http://localhost:8000`
- Swagger docs: `http://localhost:8000/docs`
- Redoc: `http://localhost:8000/redoc`
