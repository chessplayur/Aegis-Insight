@echo off
REM Aegis Insight - Windows Setup Script

echo.
echo ========================================
echo Aegis Insight - Setup for Windows
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.11+ from python.org
    pause
    exit /b 1
)

echo [1/5] Python found: 
python --version
echo.

REM Create virtual environment
echo [2/5] Creating virtual environment...
if exist venv (
    echo Virtual environment already exists. Skipping...
) else (
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
)
echo.

REM Activate virtual environment
echo [3/5] Activating virtual environment...
call venv\Scripts\activate.bat
echo Virtual environment activated
echo.

REM Install dependencies
echo [4/5] Installing dependencies (this may take a few minutes)...
pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo.

REM Copy environment file
echo [5/5] Setting up environment file...
if exist .env (
    echo .env already exists. Skipping...
) else (
    copy .env.example .env >nul
    echo Created .env file
)
echo.

echo ========================================
echo Setup completed successfully!
echo ========================================
echo.
echo Next steps:
echo 1. Edit .env with your configuration
echo.
echo 2. Run the backend:
echo    python -m uvicorn app.main:app --reload
echo.
echo 3. In another terminal, from frontend folder:
echo    npm install
echo    npm start
echo.
pause
