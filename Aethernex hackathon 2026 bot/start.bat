@echo off
REM Windows Start Script for Autism Care Companion

setlocal enabledelayedexpansion

echo.
echo ===================================================
echo  AUTISM CARE COMPANION - STARTUP SCRIPT
echo ===================================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found!
    echo Please install Python 3.9+ from python.org
    pause
    exit /b 1
)

echo [1/4] Checking Python... OK

REM Check virtual environment
if not exist venv\ (
    echo [2/4] Creating virtual environment...
    python -m venv venv
) else (
    echo [2/4] Virtual environment exists... OK
)

REM Activate virtual environment
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

echo [3/4] Activating virtual environment... OK

REM Install dependencies
echo [4/4] Installing dependencies...
pip install -r requirements.txt -q
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo [4/4] Dependencies installed... OK
echo.

REM Check for API key
if not exist .env (
    echo.
    echo ⚠️  WARNING: .env file not found!
    echo.
    echo You need an Anthropic API key to run this.
    echo.
    echo Steps:
    echo   1. Go to https://console.anthropic.com
    echo   2. Get your API key
    echo   3. Create .env file with: ANTHROPIC_API_KEY=sk-ant-your-key
    echo.
    echo Or set environment variable:
    echo   set ANTHROPIC_API_KEY=sk-ant-your-key
    echo.
) else (
    echo .env file found... OK
)

echo.
echo ===================================================
echo  ✓ Setup complete! Starting server...
echo ===================================================
echo.
echo Server running at: http://localhost:8000
echo API Docs at:      http://localhost:8000/docs
echo Web UI:           http://localhost:8000 (open index.html)
echo.
echo Press Ctrl+C to stop the server
echo.

python main.py

if errorlevel 1 (
    echo.
    echo ERROR: Server failed to start
    echo Check the error messages above
    pause
)
