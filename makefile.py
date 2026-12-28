# Variables
VENV = .venv
PYTHON = $(VENV)/bin/python
PIP = $(VENV)/bin/pip

# Set default target when running just 'make'
.DEFAULT_GOAL := help

# Declare non-file targets
.PHONY: help venv install lint format test clean

help: ## Show this help message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[0m %s\n", $$1, $$2}'

venv: ## Create a virtual environment
	python3 -m venv $(VENV)

install: venv ## Install dependencies into the virtual environment
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt

lint: ## Check code style and errors (e.g., ruff or flake8)
	$(PYTHON) -m ruff check .

format: ## Auto-format code (e.g., ruff or black)
	$(PYTHON) -m ruff format .

test: ## Run the test suite with pytest
	$(PYTHON) -m pytest

clean: ## Remove virtual environment and cache files
	rm -rf $(VENV) __pycache__ .pytest_cache .ruff_cache build dist *.egg-info
