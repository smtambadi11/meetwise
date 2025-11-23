@echo off
REM MeetWise - Quick Start Guide for Windows

echo.
echo 🚀 MeetWise - Local Development Setup
echo ======================================

REM Check if Docker is installed
where docker >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Docker is not installed. Please install Docker Desktop first.
    echo 📥 Download from: https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)

echo ✅ Docker detected

REM Check if .env file exists
if not exist ".env" (
    echo.
    echo ⚠️  .env file not found!
    echo 📋 Creating .env from .env.example...
    copy .env.example .env
    echo.
    echo 📝 Please edit .env file with your credentials:
    echo    - HF_TOKEN: Get from https://huggingface.co/settings/tokens
    echo    - NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY: Get from https://dashboard.clerk.com
    echo    - CLERK_SECRET_KEY: Get from https://dashboard.clerk.com
    echo    - NEXT_PUBLIC_STREAM_API_KEY: Get from https://dashboard.getstream.io
    echo    - STREAM_SECRET_KEY: Get from https://dashboard.getstream.io
    echo.
    echo After editing, run this script again.
    pause
    exit /b 1
)

echo ✅ .env file found

REM Start Docker containers
echo.
echo 🐳 Starting Docker containers...
docker-compose up --build

echo.
echo ✅ MeetWise is running!
echo.
echo Frontend: http://localhost:3000
echo Backend:  http://localhost:8000
echo Backend API Docs: http://localhost:8000/docs
echo.
echo Press Ctrl+C to stop the services
pause
