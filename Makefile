.PHONY: setup dev clean

PY=python3

setup:
\t$(PY) -m venv .venv
\t. .venv/bin/activate && pip install -r apps/api/requirements.txt

dev:
\t. .venv/bin/activate && UVICORN_RELOAD_DIR=apps/api uvicorn apps.api.main:app --reload --port 8000

clean:
\trm -rf .venv __pycache__ */__pycache__
