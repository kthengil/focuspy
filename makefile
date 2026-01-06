.PHONY: help venv install test build clean shell

PYTHON ?= python3
VENV   ?= .venv
PIP    := $(VENV)/bin/pip
PY     := $(VENV)/bin/python
ACTIVATE := . $(VENV)/bin/activate

help:
	@echo "Targets:"
	@echo "  make venv     - Create virtual environment"
	@echo "  make install  - Install package in editable mode"
	@echo "  make test     - Run tests"
	@echo "  make build    - Build wheel + sdist"
	@echo "  make shell    - Spawn a shell with venv activated"
	@echo "  make clean    - Remove build artifacts"

venv:
	$(PYTHON) -m venv $(VENV)
	$(PIP) install --upgrade pip

install:
	$(PIP) install -e .
	$(PIP) install pytest build

test:
	$(PY) -m pytest -v

build:
	$(PY) -m build

shell:
	@echo "Activating virtual environment..."
	@bash --rcfile <(echo '$(ACTIVATE)')

clean:
	rm -rf dist build *.egg-info .pytest_cache
