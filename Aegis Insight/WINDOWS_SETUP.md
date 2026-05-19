# Windows Setup Guide - Aegis Insight

## Prerequisites Check

Before starting, verify you have these installed:

### Python 3.11+
```cmd
python --version
```
If not installed: Download from [python.org](https://www.python.org/downloads/)

### Node.js 18+
```cmd
node --version
npm --version
```
If not installed: Download from [nodejs.org](https://nodejs.org/)

---

## Quick Setup (Recommended)

### Step 1: Backend Setup

```cmd
cd backend
setup.bat
```

This script will:
- Create a virtual environment
- Install all Python dependencies
- Create `.env` file from template

### Step 2: Configure Environment

Edit `backend/.env`:
```env
DATABASE_URL=sqlite:///./test.db
FFMPEG_PATH=ffmpeg
```

### Step 3: Run Backend

```cmd
# In backend folder (venv should still be activated)
python -m uvicorn app.main:app --reload
```

Backend will run at: `http://localhost:8000`
API Docs: `http://localhost:8000/docs`

### Step 4: Frontend Setup

Open a **new terminal window** and run:

```cmd
cd frontend
setup.bat
```

### Step 5: Run Frontend

```cmd
# In frontend folder
npm start
```

Frontend will run at: `http://localhost:3000`

---

## Manual Setup (If Automated Scripts Don't Work)

### Backend Manual Setup

```cmd
cd backend

# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate.bat

# Upgrade pip
python -m pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

# Copy environment file
copy .env.example .env

# Run backend
python -m uvicorn app.main:app --reload
```

### Frontend Manual Setup

```cmd
cd frontend

# Install dependencies
npm install

# Run frontend
npm start
```

---

## Troubleshooting

### "Python not found"
- Ensure Python is installed and in PATH
- Try: `python --version`
- If not found, reinstall Python and check "Add Python to PATH"

### "pip: command not found"
```cmd
python -m pip install --upgrade pip
```

### "venv\Scripts\activate.bat not found"
Recreate virtual environment:
```cmd
rmdir /s /q venv
python -m venv venv
venv\Scripts\activate.bat
```

### "npm not found"
- Install Node.js from nodejs.org
- Restart terminal after installation
- Verify: `npm --version`

### Torch installation fails
The updated requirements use `torch==2.2.0` which is available. If you still have issues:
```cmd
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
```

### Port already in use
If port 8000 or 3000 is already in use:

```cmd
# Find process on port 8000
netstat -ano | findstr :8000

# Kill process (replace PID)
taskkill /PID <PID> /F
```

### "Module not found" errors
Make sure virtual environment is activated:
```cmd
venv\Scripts\activate.bat
```

---

## Verify Installation

### Backend Health Check
```cmd
curl http://localhost:8000/api/v1/health
```

Expected response:
```json
{
  "status": "healthy",
  "service": "aegis-insight-backend",
  "version": "0.1.0"
}
```

### Frontend Access
Open browser: `http://localhost:3000`

---

## Environment Variables Reference

Create `backend\.env`:

```env
# Application
ENVIRONMENT=development
DEBUG=True

# REQUIRED: Groq API Key
GROQ_API_KEY=your_key_here

# REQUIRED: Pinecone (optional for MVP)
PINECONE_API_KEY=your_key_here
PINECONE_ENV=your_env

# Database (default is SQLite for dev)
DATABASE_URL=sqlite:///./test.db

# File Paths
FFMPEG_PATH=ffmpeg
UPLOAD_DIR=./uploads
TEMP_DIR=./temp

# Processing
TARGET_FPS=60
TARGET_RESOLUTION=1080p
MAX_CLIP_DURATION=600
```

---

## Next Steps

1. ✅ Backend running at `http://localhost:8000`
2. ✅ Frontend running at `http://localhost:3000`
3. Try uploading a video at http://localhost:3000/upload
4. Check API docs at http://localhost:8000/docs

---

## Getting API Keys

### Groq API Key (FREE)
1. Go to [console.groq.com](https://console.groq.com)
2. Sign up (free account)
3. Create API key
4. Add to `.env`: `GROQ_API_KEY=gsk_...`

### Pinecone API Key (Optional)
1. Go to [pinecone.io](https://pinecone.io)
2. Create free account
3. Copy credentials to `.env`

---

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| `torch==2.1.1 not found` | Already fixed in requirements.txt |
| `cp command not found` | Use `copy` on Windows (scripts do this) |
| `npm not in PATH` | Restart terminal after Node.js install |
| Port 8000 in use | Use different port: `--port 8001` |
| Import errors | Ensure venv is activated |
| Database locked | Delete `test.db` and restart |

---

## Support

- Check logs in terminal output
- Review [API Documentation](../docs/API.md)
- See [Architecture Guide](../docs/ARCHITECTURE.md)
- Check [Troubleshooting](../CONTRIBUTING.md)

Good luck! 🎮⚔️
