# MeetWise - GitHub & Free Deployment Setup

## 📋 Table of Contents
1. [GitHub Setup](#github-setup)
2. [Free Hosting Options](#free-hosting-options)
3. [Recommended Deployment Stack](#recommended-deployment-stack)
4. [Step-by-Step Deployment](#step-by-step-deployment)

---

## GitHub Setup

### Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. **Repository name:** `meetwise`
3. **Description:** "AI-powered video conferencing with transcription, diarization & summarization"
4. **Visibility:** Public (required for free deployment)
5. ✅ Do NOT initialize with README/gitignore (we have them)
6. Click **Create repository**

### Step 2: Push Project to GitHub

```bash
# Navigate to project
cd e:\MeetWise

# Configure Git (first time only)
git config --global user.email "your.email@gmail.com"
git config --global user.name "Your Name"

# Initialize and commit
git init
git add .
git commit -m "Initial commit: MeetWise - AI Video Conferencing Platform"

# Add remote and push
git remote add origin https://github.com/YOUR_USERNAME/meetwise.git
git branch -M main
git push -u origin main
```

### Step 3: GitHub Settings

After pushing:
1. Go to your repository
2. Settings → Pages
3. Source: GitHub Actions (for CI/CD)
4. Enable Branch Protection (optional)

---

## Free Hosting Options

### Option 1: Render.com (RECOMMENDED ⭐⭐⭐⭐⭐)

**Free Tier:** 
- 750 free compute hours/month
- Auto-deploy on GitHub push
- Perfect for demos
- **Best for:** Backend + Frontend

**Deployment Steps:**

#### Frontend Deployment
1. Go to https://render.com
2. Sign in with GitHub
3. Click **New +** → **Web Service**
4. Connect your GitHub repository
5. **Configuration:**
   - Name: `meetwise-frontend`
   - Environment: `Node`
   - Build Command: `npm install && npm run build`
   - Start Command: `npm start`
   - **Add Environment Variables:**
     ```
     NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=your_key
     CLERK_SECRET_KEY=your_secret
     NEXT_PUBLIC_STREAM_API_KEY=your_key
     STREAM_SECRET_KEY=your_secret
     NEXT_PUBLIC_BASE_URL=https://meetwise-backend.onrender.com
     ```
6. Click **Create Web Service**

#### Backend Deployment
1. In same Render dashboard
2. Click **New +** → **Web Service**
3. Connect same GitHub repository (you can use sub-directory)
4. **Configuration:**
   - Name: `meetwise-backend`
   - Environment: `Python`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn app:app --host 0.0.0.0 --port 10000`
   - Root Directory: `backend`
   - **Add Environment Variables:**
     ```
     HF_TOKEN=your_hugging_face_token
     OPENAI_API_KEY=your_key
     PORT=10000
     PYTHONUNBUFFERED=1
     ```
5. Click **Create Web Service**

**URLs Generated:**
- Frontend: `https://meetwise-frontend.onrender.com`
- Backend: `https://meetwise-backend.onrender.com`

---

### Option 2: Railway.app (⭐⭐⭐⭐)

**Free Tier:**
- $5 free credit/month (usually enough)
- Easy GitHub integration
- Good for both services

**Steps:**
1. Go to https://railway.app
2. Sign in with GitHub
3. Click **New Project** → **Deploy from GitHub repo**
4. Select your `meetwise` repository
5. Create 2 services:
   - **Frontend** (from `frontend/` directory)
   - **Backend** (from `backend/` directory)
6. Add environment variables for each
7. Deploy!

---

### Option 3: Vercel (Frontend Only) ⭐⭐⭐

**Free Tier:**
- Unlimited deployments
- Auto-scaling
- Best for Next.js
- **Best for:** Frontend only

**Steps:**
1. Go to https://vercel.com
2. Sign in with GitHub
3. Click **Add New** → **Project**
4. Import your GitHub repository
5. **Configuration:**
   - Root Directory: `frontend`
   - Build Command: `npm run build`
   - Environment Variables: Add all NEXT_PUBLIC_* vars
6. Deploy!

**Note:** Need backend on Railway/Render

---

### Option 4: Heroku (No Free Tier - Skip) ❌

Heroku ended free tier support. Use alternatives above.

---

## Recommended Deployment Stack

### For Complete Demonstration (No Production)

```
┌─────────────────────────────────────┐
│         Your GitHub Repo            │
└────────────────┬────────────────────┘
                 │
        ┌────────┴────────┐
        │                 │
    ┌───▼────┐       ┌────▼────┐
    │ Render │       │ Railway  │
    │ (Free) │       │ (Free)   │
    └────────┘       └──────────┘
        │                │
    ┌───▼────┐       ┌───▼────┐
    │Frontend │       │Backend  │
    │ + BK    │       │+ Front  │
    └────────┘       └─────────┘
```

**BEST OPTION:** Use **Render.com** for both
- Free tier sufficient for demos
- Easy setup
- Auto-deploys on push
- Good performance

---

## Step-by-Step Deployment

### Prerequisites
- ✅ GitHub account with repository pushed
- ✅ Clerk API keys (from https://dashboard.clerk.com)
- ✅ Stream.io API keys (from https://dashboard.getstream.io)
- ✅ Hugging Face token (from https://huggingface.co/settings/tokens)

### Complete Deployment to Render

#### Step 1: Create Frontend Service
```
1. https://render.com/dashboard
2. New → Web Service
3. Connect GitHub (select meetwise repo)
4. Settings:
   - Name: meetwise-frontend
   - Environment: Node
   - Root Directory: frontend
   - Build: npm install && npm run build
   - Start: npm start
   - Add Env Variables:
     NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY
     CLERK_SECRET_KEY
     NEXT_PUBLIC_STREAM_API_KEY
     STREAM_SECRET_KEY
     NEXT_PUBLIC_BASE_URL=https://meetwise-backend.onrender.com
5. Deploy!
```

#### Step 2: Create Backend Service
```
1. New → Web Service
2. Select same repo
3. Settings:
   - Name: meetwise-backend
   - Environment: Python
   - Root Directory: backend
   - Build: pip install -r requirements.txt
   - Start: uvicorn app:app --host 0.0.0.0 --port 10000
   - Add Env Variables:
     HF_TOKEN
     OPENAI_API_KEY (optional)
     PORT=10000
4. Deploy!
```

#### Step 3: Test Deployment
- Frontend: `https://meetwise-frontend.onrender.com`
- Backend: `https://meetwise-backend.onrender.com/docs`

---

## Local Testing Before Deployment

### Using Docker Compose

```bash
# 1. Copy environment template
cp .env.example .env

# 2. Edit .env with your keys
# (Use your text editor to fill in the values)

# 3. Run with Docker
docker-compose up --build

# 4. Access:
# Frontend: http://localhost:3000
# Backend: http://localhost:8000/docs
```

### Or Using Start Scripts

**Windows:**
```bash
./start.bat
```

**Mac/Linux:**
```bash
chmod +x start.sh
./start.sh
```

---

## Important Notes

### Environment Variables

**Frontend (.env.local or Render):**
```
NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY
CLERK_SECRET_KEY
NEXT_PUBLIC_STREAM_API_KEY
STREAM_SECRET_KEY
NEXT_PUBLIC_BASE_URL
```

**Backend (.env or Render):**
```
HF_TOKEN (required for diarization)
OPENAI_API_KEY (optional)
PORT=10000 (on Render)
```

### Getting API Keys

1. **Clerk (Authentication):**
   - Go to https://dashboard.clerk.com
   - Create application
   - Copy publishable & secret keys

2. **Stream.io (Video):**
   - Go to https://dashboard.getstream.io
   - Create application
   - Copy API key & secret

3. **Hugging Face (Diarization):**
   - Go to https://huggingface.co/settings/tokens
   - Create access token (with read permission)

4. **OpenAI (Optional):**
   - Go to https://platform.openai.com/api-keys
   - Create new API key

### Cold Start Issue

**On Render's free tier:**
- First request takes 30-60 seconds (cold start)
- Subsequent requests are fast
- Normal for free tier

**Solution:** Keep app "warm" with monitoring service:
- https://uptimerobot.com (free tier available)
- Set to ping your service every 30 minutes

---

## Troubleshooting

### "Port already in use"
```bash
# Change port in docker-compose.yml
# Or stop existing container
docker-compose down
```

### "Module not found"
```bash
# Install dependencies
cd backend
pip install -r requirements.txt

cd ../frontend
npm install
```

### "CORS errors"
- Check `NEXT_PUBLIC_BASE_URL` in frontend env
- Ensure backend URL matches exactly

### "Out of memory"
- Free tier has limited RAM
- Reduce model size in transcription.py
- Use "tiny" model instead of "base"

---

## After Deployment

### Testing Your Deployment
1. Visit frontend URL
2. Sign in with Clerk
3. Create/join meeting
4. Test transcription features
5. Try recording download

### Monitoring
- Check Render/Railway dashboard for errors
- Enable notifications
- Set up UptimeRobot for uptime monitoring

### Updating Code
```bash
# Make changes locally
# Test with docker-compose
# Push to GitHub
git push origin main

# Render auto-deploys on push!
```

---

## Cost Breakdown (Monthly)

| Service | Free Tier | Cost | Status |
|---------|-----------|------|--------|
| Render | 750 hours compute | Free | ✅ RECOMMENDED |
| Railway | $5 credit | Free | ✅ Good |
| Vercel | Unlimited | Free | ✅ Frontend only |
| GitHub | Public repos | Free | ✅ Included |
| Clerk | 10K MAU | Free | ✅ Included |
| Stream.io | 10K MAU | Free | ✅ Included |

**Total for Demo: FREE** 🎉

---

## Quick Command Reference

```bash
# Local development
docker-compose up --build

# Stop containers
docker-compose down

# Push to GitHub (triggers auto-deploy)
git push origin main

# Check logs on Render
# Use Render dashboard → Service → Logs

# Test backend API
curl https://meetwise-backend.onrender.com/docs

# Rebuild on Render
# Use dashboard → Trigger Deploy
```

---

## Next Steps

1. ✅ Push code to GitHub
2. ✅ Get API keys (Clerk, Stream, HuggingFace)
3. ✅ Create Render account
4. ✅ Deploy frontend on Render
5. ✅ Deploy backend on Render
6. ✅ Update URLs in .env
7. ✅ Test live deployment
8. ✅ Share demo link!

**Total setup time:** ~30 minutes

---

## Support Resources

- **Render Docs:** https://render.com/docs
- **Railway Docs:** https://docs.railway.app
- **Vercel Docs:** https://vercel.com/docs
- **Docker Docs:** https://docs.docker.com
- **Next.js Docs:** https://nextjs.org/docs
- **FastAPI Docs:** https://fastapi.tiangolo.com

