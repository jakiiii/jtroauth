# codefortify-starter

`codefortify-starter` is a PyPI-installable Django starter generator.

It produces a clean Django architecture and can optionally include HTMX, DRF, Docker, Celery/Redis, and database presets.

## Install

```bash
pip install codefortify-starter
```

## CLI

```bash
codefortify-startproject PROJECT_NAME [OPTIONS]
```

### Options

- `--htmx`
- `--drf`
- `--docker`
- `--celery`
- `--database [sqlite|postgres|mysql]`
- `--no-git`
- `--force`
- `--directory PATH`
- `--all`

## Examples

```bash
codefortify-startproject myproject
codefortify-startproject myproject --htmx
codefortify-startproject myproject --drf
codefortify-startproject myproject --docker
codefortify-startproject myproject --celery
codefortify-startproject myproject --docker --celery
codefortify-startproject myproject --drf --docker --celery
codefortify-startproject myproject --database postgres
codefortify-startproject myproject --database mysql
codefortify-startproject myproject --no-git
codefortify-startproject myproject --force
codefortify-startproject myproject --directory /path/to/projects
codefortify-startproject myproject --all
```

`--all` maps to:

```bash
codefortify-startproject myproject --htmx --drf --docker --celery --database postgres
```

## Database defaults

- No `--database` and no `--docker` -> `sqlite`
- No `--database` and `--docker` -> `postgres`
- `--database postgres` -> `postgres`
- `--database mysql` -> `mysql`

## Generated starter architecture

The generator always creates:

- `core/settings/base.py`, `core/settings/dev.py`, `core/settings/production.py`
- `apps/home`
- `templates/base.html`
- `static/`, `media/`
- `manage.py`
- `.env.example`
- `.gitignore`
- `README.md`
- `requirements.txt`
- basic tests

Feature overlays add files only when selected:

- HTMX: partial template and endpoint wiring
- DRF: `apps/api`, `/api/health/`, DRF settings/tests
- Docker: `Dockerfile`, compose files, entrypoint, deploy script, Docker docs
- Celery: `core/celery.py`, sample task, Celery settings

## Feature matrix

| Feature | Added by |
|---|---|
| HTMX integration | `--htmx` |
| DRF API app + health endpoint | `--drf` |
| Docker runtime + compose | `--docker` |
| Redis + Celery worker | `--celery` |
| PostgreSQL DB config | `--database postgres` (or `--docker` default) |
| MySQL DB config | `--database mysql` |

## Local development for this package

```bash
python -m pip install -e .
python -m unittest discover -s tests -p "test_*.py"
```

## Build and publish checks

```bash
python -m pip install --upgrade build twine
python -m build
twine check dist/*
```

## Local install and smoke generation

```bash
pip install -e .
codefortify-startproject demo_project
codefortify-startproject demo_api --drf
codefortify-startproject demo_full --all
```

