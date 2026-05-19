# Makefile for Aegis Insight

.PHONY: help setup install-deps start stop logs clean test lint format

help:
	@echo "Aegis Insight - Gaming Performance Analysis Platform"
	@echo ""
	@echo "Available commands:"
	@echo "  make setup         - Initial project setup"
	@echo "  make install-deps  - Install all dependencies"
	@echo "  make start         - Start all services"
	@echo "  make stop          - Stop all services"
	@echo "  make logs          - View service logs"
	@echo "  make clean         - Clean up generated files"
	@echo "  make test          - Run tests"
	@echo "  make lint          - Run linters"
	@echo "  make format        - Format code"

setup:
	@echo "Setting up Aegis Insight..."
	@mkdir -p uploads temp models
	@cp backend/.env.example backend/.env
	@echo "✓ Setup complete. Update backend/.env with your API keys."

install-deps:
	@echo "Installing Python dependencies..."
	cd backend && pip install -r requirements.txt
	@echo "Installing Node dependencies..."
	cd frontend && npm install

start:
	@echo "Starting Aegis Insight services with Docker..."
	docker-compose up -d
	@echo "✓ Services started"
	@echo "  Backend: http://localhost:8000"
	@echo "  Frontend: http://localhost:3000"
	@echo "  API Docs: http://localhost:8000/docs"

stop:
	@echo "Stopping services..."
	docker-compose down

logs:
	docker-compose logs -f

clean:
	@echo "Cleaning up..."
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -name .pytest_cache -exec rm -rf {} +
	rm -rf frontend/build frontend/node_modules
	docker-compose down -v

test:
	@echo "Running tests..."
	cd backend && pytest tests/

lint:
	@echo "Running linters..."
	cd backend && pylint app/
	cd backend && black --check app/

format:
	@echo "Formatting code..."
	cd backend && black app/
	cd frontend && npm run format

dev-backend:
	@echo "Starting backend in dev mode..."
	cd backend && python -m uvicorn app.main:app --reload

dev-frontend:
	@echo "Starting frontend in dev mode..."
	cd frontend && npm start

.env:
	@cp backend/.env.example backend/.env
	@echo "Created .env file - update with your API keys"
