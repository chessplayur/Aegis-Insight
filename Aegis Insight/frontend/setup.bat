@echo off
REM Aegis Insight Frontend - Windows Setup Script

echo.
echo ========================================
echo Aegis Insight Frontend - Setup for Windows
echo ========================================
echo.

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js is not installed or not in PATH
    echo Please install Node.js 18+ from nodejs.org
    pause
    exit /b 1
)

echo Node.js found: 
node --version
echo.

REM Check if npm is available
npm --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: npm is not installed
    pause
    exit /b 1
)

echo npm found: 
npm --version
echo.

REM Install dependencies
echo Installing dependencies (this may take a few minutes)...
call npm install
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo.

echo ========================================
echo Setup completed successfully!
echo ========================================
echo.
echo Next: Run the frontend with:
echo npm start
echo.
pause
