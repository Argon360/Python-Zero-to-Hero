# Master Graduation Project: Distributed Task Execution Engine

## The Challenge
Build a professional-grade system that manages and executes background tasks across a distributed environment. This project will test your mastery of the entire 17-module curriculum.

## Requirements

### 1. The Core (Foundations & OOP)
- Use **Advanced OOP** (ABCs, Properties, Dunder methods) to design the task and worker architecture.
- Implement strictly typed code using **Type Hinting** and **Dataclasses**.

### 2. The API (Web & Databases)
- Build a **FastAPI** web service to submit, view, and cancel tasks.
- Use **SQLAlchemy** to persist task status and results in a database (SQLite or PostgreSQL).

### 3. Execution (Concurrency & Performance)
- Implement a worker system using **Asyncio** or **Multiprocessing** to handle tasks concurrently.
- Use **Decorators** to implement a "retry" logic for failed tasks.

### 4. Engineering (QA & DevOps)
- Achieve >80% test coverage using **pytest** and **Mocking**.
- Provide a **Dockerfile** and `docker-compose.yml` to run the API, Workers, and Database.
- Include a **Poetry** `pyproject.toml` for dependency management.

### 5. Security
- Ensure all database queries are safe from SQL injection.
- Manage configuration and secrets using environment variables.

## Evaluation Criteria
- **Architectural Design**: Is the system modular and scalable?
- **Robustness**: Does it handle worker crashes and network failures gracefully?
- **Developer Experience**: Is the code well-documented and easy to set up?
- **Performance**: Can it handle a high volume of concurrent tasks?
