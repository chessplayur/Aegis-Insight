@echo off
REM Aegis Insight - Complete Windows Startup Script
REM This script sets up and runs both backend and frontend

setlocal enabledelayedexpansion

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║        Aegis Insight - Windows Startup Script             ║
echo ║    Multi-modal ML Platform for Gaming Performance         ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM Check prerequisites
echo Checking prerequisites...
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Python not found!
    echo Please install Python 3.11+ from https://www.python.org/downloads/
    pause
    exit /b 1
)
echo ✓ Python found
python --version

node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Node.js not found!
    echo Please install Node.js 18+ from https://nodejs.org/
    pause
    exit /b 1
)
echo ✓ Node.js found
node --version

npm --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: npm not found!
    pause
    exit /b 1
)
echo ✓ npm found
npm --version

echo.
echo ════════════════════════════════════════════════════════════
echo Setting up Backend...
echo ════════════════════════════════════════════════════════════
echo.

cd backend

REM Create virtual environment if doesn't exist
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ❌ Failed to create virtual environment
        pause
        exit /b 1
    )
    echo ✓ Virtual environment created
) else (
    echo ✓ Virtual environment already exists
)

echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Installing/updating dependencies...
pip install --upgrade pip >nul 2>&1
pip install -r requirements.txt >nul 2>&1
if errorlevel 1 (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)
echo ✓ Dependencies installed

echo.
if not exist .env (
    echo Creating .env file from template...
    copy .env.example .env >nul
    echo ✓ .env file created
    echo.
    echo ⚠️  IMPORTANT: Edit backend\.env with your configuration
    echo.
    pause
) else (
    echo ✓ .env file already exists
)

echo.
echo ════════════════════════════════════════════════════════════
echo Setting up Frontend...
echo ════════════════════════════════════════════════════════════
echo.

cd ..\frontend

if not exist node_modules (
    echo Installing npm dependencies...
    call npm install >nul 2>&1
    if errorlevel 1 (
        echo ❌ Failed to install npm dependencies
        pause
        exit /b 1
    )
    echo ✓ Frontend dependencies installed
) else (
    echo ✓ Frontend dependencies already installed
)

echo.
echo ════════════════════════════════════════════════════════════
echo Starting Services...
echo ════════════════════════════════════════════════════════════
echo.

echo Starting backend in new window...
start cmd /k "cd backend && venv\Scripts\activate.bat && python -m uvicorn app.main:app --reload"

echo Starting frontend in new window...
start cmd /k "cd frontend && npm start"

echo.
echo ✓ Services started in new windows!
echo.
echo ════════════════════════════════════════════════════════════
echo Access the application:
echo ════════════════════════════════════════════════════════════
echo.
echo 🌐 Frontend:      http://localhost:3000
echo 🔌 Backend:       http://localhost:8000
echo 📚 API Docs:      http://localhost:8000/docs
echo.
echo ════════════════════════════════════════════════════════════
echo.
echo To stop services: Close the terminal windows
echo To check backend health: Open http://localhost:8000/api/v1/health
echo.
echo ════════════════════════════════════════════════════════════
echo.

pause
