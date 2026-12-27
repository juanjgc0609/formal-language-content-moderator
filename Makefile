# Makefile for Social Media Content Moderator
# Python 3.8+ required

.PHONY: help install install-dev test test-coverage test-watch lint format format-check clean run run-browser check all

# Default target
help:
	@echo "Social Media Content Moderator - Development Commands"
	@echo "======================================================"
	@echo ""
	@echo "Setup & Installation:"
	@echo "  make install        Install production dependencies"
	@echo "  make install-dev    Install all dependencies (including dev tools)"
	@echo ""
	@echo "Testing:"
	@echo "  make test           Run all tests with verbose output"
	@echo "  make test-coverage  Run tests with coverage report"
	@echo "  make test-watch     Run tests in watch mode (auto-rerun on changes)"
	@echo ""
	@echo "Code Quality:"
	@echo "  make lint           Run linting checks (flake8)"
	@echo "  make format         Format code (black + isort)"
	@echo "  make check          Run all quality checks (lint + format check)"
	@echo ""
	@echo "Running:"
	@echo "  make run            Run Streamlit web application"
	@echo "  make run-browser    Open Streamlit app in browser"
	@echo ""
	@echo "Maintenance:"
	@echo "  make clean          Remove temporary files and caches"
	@echo "  make all            Run full pipeline: install, format, lint, test"

# Install production dependencies
install:
	@echo "Installing production dependencies..."
	pip install -r src/requirements.txt
	@echo "✓ Installation complete!"

# Install all dependencies (including development tools)
install-dev:
	@echo "Installing all dependencies..."
	pip install -r src/requirements.txt
	@echo "✓ Installation complete!"

# Run all tests with verbose output
test:
	@echo "Running tests..."
	python -m pytest test -v --tb=short
	@echo "✓ Tests complete!"

# Run tests with coverage report
test-coverage:
	@echo "Running tests with coverage..."
	python -m pytest test --cov=src --cov-report=html --cov-report=term-missing --cov-report=term:skip-covered -v
	@echo "✓ Coverage report generated in htmlcov/index.html"

# Run tests in watch mode (requires pytest-watch)
test-watch:
	@echo "Running tests in watch mode (Ctrl+C to stop)..."
	pytest-watch test -v

# Lint code with flake8
lint:
	@echo "Running linting checks..."
	@flake8 src/ test/ --max-line-length=120 --exclude=__pycache__,*.pyc,.pytest_cache || (echo "✗ Linting issues found" && exit 1)
	@echo "✓ Linting checks passed!"

# Format code with black and isort
format:
	@echo "Formatting code..."
	@black src/ test/ --line-length=120 --quiet
	@isort src/ test/ --profile black --line-length=120 --quiet
	@echo "✓ Code formatted!"

# Check formatting without modifying files
format-check:
	@echo "Checking code format..."
	@black src/ test/ --check --line-length=120 --quiet || (echo "✗ Code needs formatting (run 'make format')" && exit 1)
	@isort src/ test/ --check --profile black --line-length=120 --quiet || (echo "✗ Imports need sorting (run 'make format')" && exit 1)
	@echo "✓ Format check passed!"

# Run all quality checks
check: format-check lint
	@echo "✓ All quality checks passed!"

# Clean temporary files and caches
clean:
	@echo "Cleaning temporary files..."
	@find . -type f -name "*.pyc" -delete
	@find . -type d -name "__pycache__" -delete
	@rm -rf .pytest_cache/
	@rm -rf htmlcov/
	@rm -rf .coverage
	@rm -rf build/
	@rm -rf dist/
	@rm -rf *.egg-info/
	@rm -rf .eggs/
	@find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	@echo "✓ Cleanup complete!"

# Run Streamlit web application
run:
	@echo "Starting Streamlit application..."
	@echo "Opening at http://localhost:8501"
	python -m streamlit run src/ui/main.py

# Open Streamlit in browser explicitly
run-browser:
	@echo "Opening Streamlit application in browser..."
	python -m streamlit run src/ui/main.py --server.headless=false

# Full development pipeline: install, format, check, test
all: install-dev format lint test
	@echo ""
	@echo "======================================================"
	@echo "✓ Full pipeline complete!"
	@echo "======================================================"