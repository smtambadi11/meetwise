#!/bin/bash

# MeetWise - Quick Start Guide

echo "🚀 MeetWise - Local Development Setup"
echo "======================================"

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker Desktop first."
    echo "📥 Download from: https://www.docker.com/products/docker-desktop"
    exit 1
fi

echo "✅ Docker detected"

# Check if .env file exists
if [ ! -f .env ]; then
    echo ""
    echo "⚠️  .env file not found!"
    echo "📋 Creating .env from .env.example..."
    cp .env.example .env
    echo ""
    echo "📝 Please edit .env file with your credentials:"
    echo "   - HF_TOKEN: Get from https://huggingface.co/settings/tokens"
    echo "   - NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY: Get from https://dashboard.clerk.com"
    echo "   - CLERK_SECRET_KEY: Get from https://dashboard.clerk.com"
    echo "   - NEXT_PUBLIC_STREAM_API_KEY: Get from https://dashboard.getstream.io"
    echo "   - STREAM_SECRET_KEY: Get from https://dashboard.getstream.io"
    echo ""
    echo "After editing, run this script again."
    exit 1
fi

echo "✅ .env file found"

# Start Docker containers
echo ""
echo "🐳 Starting Docker containers..."
docker-compose up --build

echo ""
echo "✅ MeetWise is running!"
echo ""
echo "Frontend: http://localhost:3000"
echo "Backend:  http://localhost:8000"
echo "Backend API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop the services"
