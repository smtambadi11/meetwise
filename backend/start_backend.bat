@echo off
REM Backend Startup Script for MeetWise
REM Start FastAPI with Uvicorn

cd /d e:\MeetWise\backend

REM Check if venv exists, if not create it
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install/update requirements
echo Installing dependencies...
pip install -r requirements.txt

REM Start backend
echo.
echo ========================================
echo Starting MeetWise Backend Server
echo ========================================
echo Server will run on: http://localhost:8000
echo API Documentation: http://localhost:8000/docs
echo Health Check: http://localhost:8000/health
echo ========================================
echo.

uvicorn app:app --reload --host localhost --port 8000

pause
