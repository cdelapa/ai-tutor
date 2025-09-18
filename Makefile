.PHONY: setup dev clean

VENV := .venv
PY := $(VENV)/bin/python
PIP := $(VENV)/bin/pip

setup:
	python3 -m venv $(VENV)
	$(PY) -m pip install --upgrade pip
	$(PIP) install -r apps/api/requirements.txt

dev:
	$(PY) -m uvicorn apps.api.main:app --reload --port 8000

clean:
	rm -rf $(VENV) .pytest_cache
	# remove __pycache__ safely even if none exist
	find . -type d -name "__pycache__" -prune -exec rm -rf {} +

