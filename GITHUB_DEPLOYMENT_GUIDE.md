# MeetWise - GitHub & Deployment Setup Guide

## Step 1: Prepare GitHub Repository

### 1.1 Create GitHub Repository
1. Go to https://github.com/new
2. Create a new repository with the name: `meetwise` (or your preferred name)
3. Description: "AI-powered video conferencing platform with transcription, diarization, and summarization"
4. Choose **Public** for full website hosting
5. **Do NOT** initialize with README, .gitignore, or license (we have them)
6. Click "Create repository"

### 1.2 Initialize Local Git (if not already done)
```bash
cd e:\MeetWise
git init
git add .
git commit -m "Initial commit: MeetWise AI video conferencing platform"
```

### 1.3 Add Remote and Push
```bash
git remote add origin https://github.com/YOUR_USERNAME/meetwise.git
git branch -M main
git push -u origin main
```

---

## Step 2: Environment Setup

### 2.1 Frontend Environment Variables
Create `frontend/.env.local`:
```env
# Authentication
NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=your_clerk_public_key
CLERK_SECRET_KEY=your_clerk_secret_key

# Video Conferencing
NEXT_PUBLIC_STREAM_API_KEY=your_stream_api_key
STREAM_SECRET_KEY=your_stream_secret_key

# API Base URL
NEXT_PUBLIC_BASE_URL=http://localhost:3000
```

### 2.2 Backend Environment Variables
Create `backend/.env`:
```env
# Hugging Face Token (for pyannote)
HF_TOKEN=your_hugging_face_token

# OpenAI API Key (optional, for future GPT integration)
OPENAI_API_KEY=your_openai_api_key

# Backend Server
BACKEND_URL=http://localhost:8000
PORT=8000
```

---

## Step 3: Local Development Setup

### 3.1 Backend Setup
```bash
cd backend
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 3.2 Frontend Setup
```bash
cd frontend
npm install
# or
yarn install
# or
pnpm install
```

### 3.3 Start Backend
```bash
cd backend
python -m uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

### 3.4 Start Frontend
```bash
cd frontend
npm run dev
# Access at http://localhost:3000
```

---

## Step 4: Deployment Options

### Option A: Vercel (Frontend Only - Recommended)

#### 4A.1 Deploy Frontend to Vercel
1. Sign up at https://vercel.com
2. Import your GitHub repository
3. Configure build settings:
   - Framework: Next.js
   - Build Command: `npm run build`
   - Output Directory: `.next`
4. Add environment variables in Vercel dashboard
5. Deploy!

#### 4A.2 Environment Variables in Vercel
Add these in Project Settings > Environment Variables:
```
NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY
CLERK_SECRET_KEY
NEXT_PUBLIC_STREAM_API_KEY
STREAM_SECRET_KEY
NEXT_PUBLIC_BASE_URL (production URL)
```

---

### Option B: Railway.app (Backend + Frontend)

#### 4B.1 Deploy Backend to Railway
1. Sign up at https://railway.app
2. Connect GitHub repository
3. Create new service from repository
4. Select `backend` directory as root
5. Add environment variables:
   - `HF_TOKEN`
   - `OPENAI_API_KEY`
   - `PORT=8000`
6. Railway auto-deploys on push!

#### 4B.2 Deploy Frontend to Railway
1. Create another service in same project
2. Select `frontend` directory
3. Add build command: `npm run build`
4. Add start command: `npm start`
5. Add environment variables for production

---

### Option C: Heroku (Alternative Backend)

#### 4C.1 Backend Deployment to Heroku
```bash
# Login to Heroku
heroku login

# Create Heroku app
heroku create your-app-name

# Add buildpacks (in order)
heroku buildpacks:add heroku/python
heroku buildpacks:add --index 1 https://github.com/xrisk/heroku-ffmpeg-buildpack.git

# Set environment variables
heroku config:set HF_TOKEN=your_token
heroku config:set OPENAI_API_KEY=your_key

# Deploy
git push heroku main
```

---

### Option D: Docker Containerization (Recommended for Production)

#### 4D.1 Create Backend Dockerfile
File: `backend/Dockerfile`
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    ffmpeg \
    libsndfile1 \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Expose port
EXPOSE 8000

# Run application
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### 4D.2 Create Frontend Dockerfile
File: `frontend/Dockerfile`
```dockerfile
FROM node:20-alpine AS builder

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .
RUN npm run build

FROM node:20-alpine

WORKDIR /app

COPY package*.json ./
RUN npm install --production

COPY --from=builder /app/.next ./.next
COPY --from=builder /app/public ./public

EXPOSE 3000

CMD ["npm", "start"]
```

#### 4D.3 Create docker-compose.yml
File: `docker-compose.yml`
```yaml
version: '3.8'

services:
  backend:
    build:
      context: ./backend
    ports:
      - "8000:8000"
    environment:
      - HF_TOKEN=${HF_TOKEN}
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - PORT=8000
    volumes:
      - ./backend/uploads:/app/uploads

  frontend:
    build:
      context: ./frontend
    ports:
      - "3000:3000"
    environment:
      - NEXT_PUBLIC_BASE_URL=http://localhost:8000
      - NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=${NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY}
      - NEXT_PUBLIC_STREAM_API_KEY=${NEXT_PUBLIC_STREAM_API_KEY}
    depends_on:
      - backend

volumes:
  uploads:
```

---

## Step 5: Production Deployment Recommendations

### Recommended Stack for Production:
1. **Frontend:** Vercel (free tier available, auto-scaling)
2. **Backend:** Railway.app or Render (free tier available)
3. **Database:** MongoDB Atlas (free tier available)
4. **Storage:** AWS S3 or similar for recordings

### Production Checklist:
- [ ] Update `NEXT_PUBLIC_BASE_URL` to production backend URL
- [ ] Enable CORS in backend for production domain
- [ ] Set up HTTPS/SSL certificates
- [ ] Configure custom domain
- [ ] Set up monitoring and error tracking (Sentry)
- [ ] Enable rate limiting on APIs
- [ ] Set up automatic backups
- [ ] Configure CDN for media files

---

## Step 6: GitHub Setup

### 6.1 Add README.md
Already included in project root

### 6.2 Add License
```bash
# Choose MIT, Apache, or GPL license and add to LICENSE file
```

### 6.3 Add GitHub Workflows (CI/CD)

Create `.github/workflows/deploy.yml`:
```yaml
name: Deploy

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Deploy Backend
      run: |
        # Your deployment script here
    
    - name: Deploy Frontend
      run: |
        # Your deployment script here
```

---

## Step 7: Security Best Practices

### 7.1 Secrets Management
1. Never commit `.env` files
2. Use GitHub Secrets for sensitive data
3. Rotate API keys regularly

### 7.2 API Security
- [ ] Enable CORS properly
- [ ] Rate limit requests
- [ ] Validate all inputs
- [ ] Use HTTPS only
- [ ] Implement authentication/authorization

### 7.3 Data Security
- [ ] Encrypt sensitive data
- [ ] Use HTTPS for all communications
- [ ] Regular security audits
- [ ] Monitor for vulnerabilities

---

## Step 8: Monitoring & Maintenance

### 8.1 Error Tracking
```bash
# Add Sentry for error tracking
npm install --save @sentry/nextjs
```

### 8.2 Performance Monitoring
- Use Vercel Analytics for frontend
- Set up backend monitoring on deployment platform

### 8.3 Regular Updates
- Keep dependencies updated
- Monitor security advisories
- Perform regular backups

---

## Deployment Platforms Comparison

| Platform | Frontend | Backend | Cost | Ease |
|----------|----------|---------|------|------|
| **Vercel** | ⭐⭐⭐⭐⭐ | ⭐ | Free | Very Easy |
| **Railway** | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Free | Easy |
| **Render** | ⭐⭐⭐ | ⭐⭐⭐⭐ | Free | Easy |
| **Heroku** | ⭐⭐⭐ | ⭐⭐⭐⭐ | Paid | Easy |
| **AWS** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Paid | Hard |
| **Docker** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Flexible | Medium |

---

## Quick Start Commands

### Initialize Git & Push to GitHub
```bash
cd e:\MeetWise
git config --global user.email "your.email@example.com"
git config --global user.name "Your Name"
git init
git add .
git commit -m "Initial commit: MeetWise"
git remote add origin https://github.com/YOUR_USERNAME/meetwise.git
git push -u origin main
```

### Local Development
```bash
# Terminal 1: Backend
cd backend && source venv/bin/activate && python -m uvicorn app:app --reload

# Terminal 2: Frontend
cd frontend && npm run dev
```

### Docker Deployment
```bash
docker-compose up --build
```

---

## Support & Resources

- **Next.js Docs:** https://nextjs.org/docs
- **FastAPI Docs:** https://fastapi.tiangolo.com
- **Vercel Docs:** https://vercel.com/docs
- **Railway Docs:** https://docs.railway.app
- **Stream Video Docs:** https://getstream.io/video/docs

