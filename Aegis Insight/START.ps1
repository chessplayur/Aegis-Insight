# Aegis Insight - Windows PowerShell Startup Script
# Run with: powershell -ExecutionPolicy Bypass -File START.ps1

Write-Host ""
Write-Host "╔════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║        Aegis Insight - Windows Startup Script             ║" -ForegroundColor Cyan
Write-Host "║    Multi-modal ML Platform for Gaming Performance         ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

# Check prerequisites
Write-Host "Checking prerequisites..." -ForegroundColor Yellow
Write-Host ""

$pythonFound = $null -ne (Get-Command python -ErrorAction SilentlyContinue)
if ($pythonFound) {
    Write-Host "✓ Python found" -ForegroundColor Green
    python --version
} else {
    Write-Host "❌ ERROR: Python not found!" -ForegroundColor Red
    Write-Host "Please install Python 3.11+ from https://www.python.org/downloads/" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

$nodeFound = $null -ne (Get-Command node -ErrorAction SilentlyContinue)
if ($nodeFound) {
    Write-Host "✓ Node.js found" -ForegroundColor Green
    node --version
} else {
    Write-Host "❌ ERROR: Node.js not found!" -ForegroundColor Red
    Write-Host "Please install Node.js 18+ from https://nodejs.org/" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

$npmFound = $null -ne (Get-Command npm -ErrorAction SilentlyContinue)
if ($npmFound) {
    Write-Host "✓ npm found" -ForegroundColor Green
    npm --version
} else {
    Write-Host "❌ ERROR: npm not found!" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "Setting up Backend..." -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""

Push-Location backend

# Create virtual environment
if (Test-Path "venv") {
    Write-Host "✓ Virtual environment already exists" -ForegroundColor Green
} else {
    Write-Host "Creating virtual environment..."
    python -m venv venv
    Write-Host "✓ Virtual environment created" -ForegroundColor Green
}

Write-Host ""
Write-Host "Installing/updating dependencies (this may take a few minutes)..."
& ".\venv\Scripts\pip.exe" install --upgrade pip 2>&1 | Out-Null
& ".\venv\Scripts\pip.exe" install -r requirements.txt 2>&1 | Out-Null
Write-Host "✓ Dependencies installed" -ForegroundColor Green

Write-Host ""
if (-not (Test-Path ".env")) {
    Write-Host "Creating .env file from template..."
    Copy-Item .env.example .env -Force
    Write-Host "✓ .env file created" -ForegroundColor Green
    Write-Host ""
    Write-Host "⚠️  IMPORTANT: Edit backend\.env with your configuration" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Press Enter to continue"
} else {
    Write-Host "✓ .env file already exists" -ForegroundColor Green
}

Pop-Location

Write-Host ""
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "Setting up Frontend..." -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""

Push-Location frontend

if (Test-Path "node_modules") {
    Write-Host "✓ Frontend dependencies already installed" -ForegroundColor Green
} else {
    Write-Host "Installing npm dependencies (this may take a minute)..."
    npm install 2>&1 | Out-Null
    Write-Host "✓ Frontend dependencies installed" -ForegroundColor Green
}

Pop-Location

Write-Host ""
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "Starting Services..." -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""

# Get full paths
$projectRoot = $PSScriptRoot
$backendPath = Join-Path $projectRoot "backend"
$frontendPath = Join-Path $projectRoot "frontend"

# Start backend
Write-Host "Starting backend in new window..." -ForegroundColor Yellow
$backendCmd = "cd /d `"$backendPath`" && venv\Scripts\activate.bat && python -m uvicorn app.main:app --reload"
Start-Process -FilePath "cmd.exe" -ArgumentList "/k", $backendCmd -WindowStyle Normal

Start-Sleep -Seconds 3

# Start frontend
Write-Host "Starting frontend in new window..." -ForegroundColor Yellow
$frontendCmd = "cd /d `"$frontendPath`" && npm start"
Start-Process -FilePath "cmd.exe" -ArgumentList "/k", $frontendCmd -WindowStyle Normal

Write-Host ""
Write-Host "✓ Services started in new windows!" -ForegroundColor Green
Write-Host ""
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "Access the application:" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "🌐 Frontend:      http://localhost:3000" -ForegroundColor Green
Write-Host "🔌 Backend:       http://localhost:8000" -ForegroundColor Green
Write-Host "📚 API Docs:      http://localhost:8000/docs" -ForegroundColor Green
Write-Host ""
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "  1. Edit 'backend\.env' with your configuration" -ForegroundColor Yellow
Write-Host "  2. Refresh your browser to see changes" -ForegroundColor Yellow
Write-Host "  3. Close terminal windows to stop services" -ForegroundColor Yellow
Write-Host ""
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""

Read-Host "Press Enter to exit this window"
