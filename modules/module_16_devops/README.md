# Module 16: DevOps & Deployment

## Objectives
- Containerize apps with **Docker**.
- Set up **CI/CD** with GitHub Actions.
- Deploy a Python app to the cloud.

## 1. Dockerizing Python
A `Dockerfile` defines the environment your app needs to run.

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

## 2. GitHub Actions (CI)
Automate your tests every time you push code.

```yaml
# .github/workflows/main.yml
name: Python Tests
on: [push]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Run tests
      run: pytest
```

## Exercises
1. Create a `Dockerfile` for your FastAPI project.
2. Set up a GitHub Action that runs your test suite automatically.
