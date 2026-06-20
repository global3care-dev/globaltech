@echo off
REM SOLARIAN Website Startup Script (Windows)
REM This script sets up and runs the Flask application

echo.
echo ===============================================
echo     SOLARIAN Solar Energy Website
echo ===============================================
echo.

REM Check Python
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (^
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from python.org
    pause
    exit /b 1
)

echo [✓] Python found

REM Create virtual environment if not exists
if not exist "venv" (
    echo.
    echo Creating virtual environment...
    python -m venv venv
    echo [✓] Virtual environment created
)

REM Activate virtual environment
echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo [✓] Virtual environment activated

REM Install dependencies
echo.
echo Installing/updating requirements...
pip install -q -r requirements.txt
echo [✓] Requirements installed

REM Start Flask app
echo.
echo ===============================================
echo Starting SOLARIAN Website...
echo ===============================================
echo.
echo Opening at: http://localhost:5000
echo Admin Login: http://localhost:5000/admin/login
echo.
echo Press CTRL+C to stop the server
echo.

python app.py

pause
