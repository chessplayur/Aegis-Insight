# Installation & Setup Guide

## Prerequisites

- Python 3.11+
- Node.js 18+
- Docker & Docker Compose (for containerized setup)
- FFmpeg (for video processing)
- NVIDIA GPU (recommended, for faster inference)

## Quick Start (Local Development)

### 1. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your configuration

# Run backend
python -m uvicorn app.main:app --reload
```

Backend will be available at `http://localhost:8000`

### 2. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm start
```

Frontend will be available at `http://localhost:3000`

## Docker Setup (Recommended)

### 1. Configure Environment

```bash
cp backend/.env.example backend/.env
# Edit backend/.env with your configuration
```

### 2. Build and Run with Docker Compose

```bash
docker-compose up -d
```

Services will be available at:
- Backend: `http://localhost:8000`
- Frontend: `http://localhost:3000`
- PostgreSQL: `localhost:5432`
- Redis: `localhost:6379`

### 3. View Logs

```bash
docker-compose logs -f backend
docker-compose logs -f frontend
```

## Configuration

### Environment Variables

Create `backend/.env`:

```env
# Application
ENVIRONMENT=development
DEBUG=True

# Database
DATABASE_URL=sqlite:///./test.db  # For dev
# DATABASE_URL=postgresql://user:password@localhost/aegis_insight  # For prod

# File Paths
FFMPEG_PATH=ffmpeg
UPLOAD_DIR=./uploads
TEMP_DIR=./temp

# Processing Settings
TARGET_FPS=60
TARGET_RESOLUTION=1080p
MAX_CLIP_DURATION=600
```

## API Keys

### Groq AI Integration

1. Sign up at [console.groq.com](https://console.groq.com)
2. Create an API key
3. Add to `.env`: `GROQ_API_KEY=your_key`

### Pinecone Vector Database

1. Sign up at [pinecone.io](https://pinecone.io)
2. Create a project
3. Add credentials to `.env`

## Useful Commands

```bash
# Backend health check
curl http://localhost:8000/api/v1/health

# API Documentation
# Open http://localhost:8000/docs in browser

# Run tests
cd backend && pytest tests/

# Format code
cd backend && black app/

# Lint code
cd backend && pylint app/

# Stop Docker services
docker-compose down

# Clean up everything
docker-compose down -v
rm -rf uploads temp
```

## Troubleshooting

### Port Already in Use

If port 8000 or 3000 is already in use:

```bash
# Find and kill process on port 8000
lsof -ti:8000 | xargs kill -9  # macOS/Linux
netstat -ano | findstr :8000   # Windows
```

### Groq API Not Responding

- Check API key is correct
- Verify internet connection
- Check Groq service status

### Database Connection Error

- Ensure PostgreSQL is running (if using it)
- Check DATABASE_URL in .env
- Run migrations if needed

## Development Workflow

1. Make changes in `backend/app` or `frontend/src`
2. Backend auto-reloads with `--reload` flag
3. Frontend hot-reloads in dev mode
4. Test changes at http://localhost:3000
5. Submit pull request

## Performance Tuning

### GPU Acceleration

Install CUDA-compatible PyTorch:

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### Model Optimization

- Use TensorRT for inference optimization
- Quantize models for faster inference
- Use batch processing for multiple frames

## Next Steps

- Review [API Documentation](../docs/API.md)
- Explore [Architecture](../docs/ARCHITECTURE.md)
- Check [Roadmap](../docs/ROADMAP.md)
