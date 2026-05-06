# modules, bounded context and task generation test

Production-ready Clean Architecture boilerplate using **Python**, **FastAPI**, **Next.js**, and **PostgreSQL**.

## Setup

> Dependencies are not installed in this scaffold. Install them in your preferred environment.

### Backend
- Create a Python virtual environment
- Install dependencies from `pyproject.toml`
- Run the API:
  - `uvicorn src.interfaces.api.main:app --reload --host 0.0.0.0 --port 8000`

### Web
- Install Node dependencies
- Run the web app:
  - `npm run dev:web`

### Full dev mode
- `npm run dev`

## Clean Architecture layers

- `src/domain/` — Entities, Value Objects, Repository Interfaces, Domain Services
- `src/application/` — Use Cases, DTOs, Application Services
- `src/infrastructure/` — Database and external system implementations
- `src/interfaces/` — HTTP route handlers, controllers, and entry points

## Example flow

1. Interface receives an HTTP request.
2. Interface calls an application use case.
3. Use case orchestrates domain objects.
4. Infrastructure provides repository implementations.

## Project structure

This scaffold keeps the dependency direction inward:

`interfaces → application → domain`

`infrastructure → application → domain`
