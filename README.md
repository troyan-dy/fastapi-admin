# fastapi-admin

[![Lint and run tests](https://github.com/troyan-dy/fastapi-admin/actions/workflows/lint_and_test.yml/badge.svg)](https://github.com/troyan-dy/fastapi-admin/actions/workflows/lint_and_test.yml)

Minimal FastAPI service starter featuring an async `/ping` health-check endpoint, Docker / Docker Compose support, strict static analysis (`mypy`, `flake8`, `wemake-python-styleguide`), `black`/`isort` formatting, and async tests powered by `pytest` + `httpx`.

## Requirements
- Python 3.14+
- Docker & Docker Compose (optional, for containerized runs)

## Getting Started

### Install dependencies
```bash
make setup
```

### Run locally
```bash
python3.14 -m app.app
```

### Run with Docker
```bash
make start
make stop
```

## Development Commands

- **Tests**: `make test`
- **Lint & typecheck**: `make lint` (`mypy` + `flake8`)
- **Styleguide (WPS)**: `make wps` (`flake8 app tests --select=WPS`)
- **Format**: `make format` (`black` + `isort`)

## API Usage

```bash
curl -X GET http://localhost:8000/ping
```

Response:

```text
pong
```
