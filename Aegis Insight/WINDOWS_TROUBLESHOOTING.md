# Windows Troubleshooting Guide - Aegis Insight

## Common Issues & Solutions

### Issue: "python: command not found" or "python is not recognized"

**Solution:**
1. Python is not installed or not in PATH
2. Download from [python.org](https://www.python.org/downloads/)
3. **IMPORTANT**: During installation, check "Add Python to PATH"
4. Restart your terminal after installation
5. Verify: `python --version`

---

### Issue: "No module named uvicorn" or other import errors

**Solution:**
Make sure your virtual environment is activated:
```cmd
cd backend
venv\Scripts\activate.bat
```

The prompt should show `(venv)` at the start. Then reinstall:
```cmd
pip install -r requirements.txt
```

---

### Issue: "torch==2.X not found" or PyTorch installation fails

**Solution:**
The requirements.txt has been updated to use `torch==2.2.0` which is available.

If you still encounter issues, try:
```cmd
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
```

For GPU support (NVIDIA only):
```cmd
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

---

### Issue: "npm: command not found" or "npm is not recognized"

**Solution:**
1. Node.js is not installed
2. Download from [nodejs.org](https://nodejs.org/) (LTS recommended)
3. Run the installer and complete installation
4. Restart your terminal
5. Verify: `npm --version`

---

### Issue: "Port 8000 already in use" or "Port 3000 already in use"

**Solution 1: Find and kill the process**
```cmd
# Find process on port 8000
netstat -ano | findstr :8000

# Kill the process (replace PID)
taskkill /PID <PID> /F
```

**Solution 2: Use different ports**
```cmd
# Backend on different port
python -m uvicorn app.main:app --reload --port 8001

# Frontend on different port
set PORT=3001
npm start
```

---

### Issue: ".env file not found" or configuration errors

**Solution:**
Make sure you're in the backend folder and run:
```cmd
cd backend
copy .env.example .env
```

Edit the `.env` file with your Groq API key:
```env
GROQ_API_KEY=your_actual_key_here
```

---

### Issue: "cp is not recognized as an internal or external command"

**Solution:**
`cp` is a Linux command. On Windows, use:
```cmd
copy .env.example .env
```

Or if you have Git Bash installed, use Git Bash terminal.

---

### Issue: Virtual environment activation fails

**Solution:**
```cmd
# Delete old venv
rmdir /s /q venv

# Recreate it
python -m venv venv

# Activate
venv\Scripts\activate.bat

# Install dependencies
pip install -r requirements.txt
```

---

### Issue: "FileNotFoundError" or path-related errors

**Solution:**
Make sure you're in the correct directory:

```cmd
# Check current directory
cd

# Navigate to project
cd C:\Users\YourUsername\Downloads\Aegis Insight

# Verify structure
dir

# Should see: backend, frontend, docs, etc.
```

---

### Issue: Backend starts but frontend won't connect

**Solution:**
1. Check backend is running: Open `http://localhost:8000/api/v1/health`
2. Check frontend is running: Open `http://localhost:3000`
3. Check browser console for errors (F12)
4. Check that both terminals show startup messages
5. Wait 30 seconds for React to compile on first run

---

### Issue: "Certificate verify failed" or SSL errors

**Solution:**
If you get SSL certificate errors:
```cmd
pip install --trusted-host pypi.python.org --trusted-host files.pythonhosted.org requests
```

Or disable SSL verification temporarily (not recommended for production):
```cmd
pip install -i https://pypi.org/simple/ -r requirements.txt
```

---

### Issue: Database errors or "test.db is locked"

**Solution:**
```cmd
# Delete and recreate database
del backend\test.db

# Restart backend
python -m uvicorn app.main:app --reload
```

---

### Issue: "Permission denied" or "Access is denied"

**Solution:**
1. Run terminal as Administrator (right-click → Run as administrator)
2. Try again
3. Some antivirus software may block operations - check Windows Defender or antivirus settings

---

### Issue: Package installation is very slow

**Solution:**
Upgrade pip first:
```cmd
python -m pip install --upgrade pip
```

Use official PyPI index:
```cmd
pip install -r requirements.txt -i https://pypi.org/simple/
```

Or try a different index:
```cmd
pip install -i https://mirrors.aliyun.com/pypi/simple -r requirements.txt
```

---

### Issue: "ModuleNotFoundError: No module named 'app'"

**Solution:**
Make sure you're running from the `backend` directory:
```cmd
cd backend
python -m uvicorn app.main:app --reload
```

Not from the root project directory.

---

### Issue: Frontend build fails with memory error

**Solution:**
```cmd
# Increase Node memory
set NODE_OPTIONS=--max-old-space-size=4096

# Then run
npm start
```

---

## Quick Health Checks

### Backend Health
```cmd
# Open in browser or use curl
curl http://localhost:8000/api/v1/health

# Should return:
{
  "status": "healthy",
  "service": "aegis-insight-backend",
  "version": "0.1.0"
}
```

### Frontend Health
```cmd
# Just open in browser
http://localhost:3000
```

### Check Services Running
```cmd
netstat -ano | findstr :8000
netstat -ano | findstr :3000
```

---

## Getting Help

1. Check this troubleshooting guide
2. Read [WINDOWS_SETUP.md](WINDOWS_SETUP.md)
3. Check [docs/API.md](docs/API.md) for API issues
4. Check [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for architecture questions
5. Look at terminal output for error messages

---

## Terminal Commands Reference

| Task | Command |
|------|---------|
| Create venv | `python -m venv venv` |
| Activate venv | `venv\Scripts\activate.bat` |
| Deactivate venv | `deactivate` |
| Install deps | `pip install -r requirements.txt` |
| Run backend | `python -m uvicorn app.main:app --reload` |
| Run frontend | `npm start` |
| Install npm deps | `npm install` |
| Check Python version | `python --version` |
| Check Node version | `node --version` |
| Check npm version | `npm --version` |
| Kill process on port | `taskkill /PID <PID> /F` |
| Find process on port | `netstat -ano \| findstr :PORT` |

---

## Still Having Issues?

1. Check terminal output carefully for the actual error
2. Google the error message
3. Verify all prerequisites are installed correctly
4. Try a clean reinstall of dependencies
5. Check Windows Defender/Antivirus isn't blocking

Good luck! 🎮⚔️
