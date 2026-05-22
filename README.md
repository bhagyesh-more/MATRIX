# Matrix

Matrix is a futuristic technology platform designed as an AI-ready enterprise ecosystem. It includes a modern Next.js frontend, a FastAPI backend, PostgreSQL persistence, Redis caching, JWT authentication, OAuth integration, and production-grade DevOps tooling.

## Structure

- `src/` — Next.js 15 App Router frontend
- `backend/` — FastAPI backend with modular APIs
- `docker-compose.yml` — Local development stack with PostgreSQL and Redis
- `nginx.conf` — Reverse proxy config for frontend and backend
- `.github/workflows/ci.yml` — CI build pipeline

## Local setup

1. Copy `.env.example` to `.env`
2. Configure secrets and service credentials
3. Run:
   ```bash
   docker compose up --build
   ```
4. Open:
   - Frontend: http://localhost:3000
   - Backend: http://localhost:8000
   - Swagger docs: http://localhost:8000/docs
