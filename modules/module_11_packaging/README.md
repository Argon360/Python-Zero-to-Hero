# Module 11: Packaging & Project Structure

## Objectives
- Understand the **Import System**.
- Manage dependencies with **Poetry**.
- Build and structure a professional Python package.

## 1. Modules vs. Packages
- A **Module** is a single `.py` file.
- A **Package** is a directory containing an `__init__.py` file (and other modules).

## 2. Virtual Environments & Poetry
Virtual environments keep project dependencies isolated.
`poetry` is a modern tool that handles both environments and dependency management.

```bash
# Initialize a new project
poetry init

# Add a dependency
poetry add requests

# Run code inside the environment
poetry run python main.py
```

## 3. pyproject.toml
The `pyproject.toml` file is the modern standard for defining project metadata and build requirements.

```toml
[tool.poetry]
name = "my-awesome-app"
version = "0.1.0"
description = "A great Python project"
authors = ["Your Name <you@example.com>"]

[tool.poetry.dependencies]
python = "^3.10"
requests = "^2.28.1"
```

## Exercises
1. Structure a project with a `src/` directory and a `tests/` directory.
2. Create a `pyproject.toml` file and successfully install dependencies using it.
