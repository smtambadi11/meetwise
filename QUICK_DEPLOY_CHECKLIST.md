# MeetWise - Quick Deployment Checklist

## ✅ Pre-Deployment Verification

- [ ] All `.gitignore` files are in place
- [ ] `requirements.txt` has all dependencies
- [ ] `.env.example` has all variables
- [ ] `docker-compose.yml` configured correctly
- [ ] `frontend/Dockerfile` ready
- [ ] `backend/Dockerfile` ready
- [ ] GitHub Actions workflow in place

**Status:** ✅ ALL COMPLETE

---

## 📋 GitHub Setup (5 minutes)

```bash
# 1. Create repo on github.com/new
# 2. Name it: meetwise
# 3. DON'T initialize, just create

# 4. In your terminal:
cd e:\MeetWise

# 5. One-time config (if first time)
git config --global user.email "your@email.com"
git config --global user.name "Your Name"

# 6. Initialize and push
git init
git add .
git commit -m "Initial: MeetWise Platform"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/meetwise.git
git push -u origin main

# Done! Your code is now on GitHub
```

**Time:** ~5 minutes

---

## 🔑 Required API Keys (Get These First!)

### 1. Clerk Authentication
- **URL:** https://dashboard.clerk.com
- **Create:** New application
- **Copy:** Publishable Key & Secret Key
- **Free tier:** Yes ✅

### 2. Stream.io Video API
- **URL:** https://dashboard.getstream.io
- **Create:** New app
- **Copy:** API Key & Secret
- **Free tier:** Yes ✅

### 3. Hugging Face Token
- **URL:** https://huggingface.co/settings/tokens
- **Create:** New token (read permission)
- **Copy:** Full token
- **Free tier:** Yes ✅

### Optional: OpenAI API
- **URL:** https://platform.openai.com/api-keys
- **For:** Future GPT integration
- **Free tier:** Trial credits only

---

## 🚀 Deployment to Render.com (20 minutes)

### Frontend Service

```
1. Go to https://render.com
2. Sign in with GitHub
3. Click: New → Web Service
4. Select your meetwise repository
5. Fill in:
   Name: meetwise-frontend
   Environment: Node
   Root Dir: frontend
   Build: npm install && npm run build
   Start: npm start
   
6. Add Environment Variables:
   NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY = [from Clerk]
   CLERK_SECRET_KEY = [from Clerk]
   NEXT_PUBLIC_STREAM_API_KEY = [from Stream]
   STREAM_SECRET_KEY = [from Stream]
   NEXT_PUBLIC_BASE_URL = https://meetwise-backend.onrender.com
   
7. Click: Deploy
8. Wait ~5 minutes
9. Copy your URL: https://meetwise-frontend.onrender.com
```

### Backend Service

```
1. Same dashboard → New → Web Service
2. Select your meetwise repository
3. Fill in:
   Name: meetwise-backend
   Environment: Python
   Root Dir: backend
   Build: pip install -r requirements.txt
   Start: uvicorn app:app --host 0.0.0.0 --port 10000
   
4. Add Environment Variables:
   HF_TOKEN = [from Hugging Face]
   PORT = 10000
   PYTHONUNBUFFERED = 1
   OPENAI_API_KEY = [optional]
   
5. Click: Deploy
6. Wait ~10 minutes (first time is slower)
7. Copy your URL: https://meetwise-backend.onrender.com
```

### Testing Deployment

```
Frontend: https://meetwise-frontend.onrender.com
Backend API: https://meetwise-backend.onrender.com/docs

✓ Can you load the frontend?
✓ Can you sign in?
✓ Can you create a meeting?
✓ Can you start a recording?
```

**Time:** ~20 minutes

---

## 🔄 Auto-Deploy on Updates

Your code is now on autopilot! Here's what happens:

```
You push to main branch
        ↓
GitHub receives push
        ↓
GitHub Actions triggered
        ↓
Tests run
        ↓
Docker images built
        ↓
Deployed to Render
        ↓
Live updates automatically! 🎉
```

To update:
```bash
# Make your changes
git add .
git commit -m "Feature: description"
git push origin main

# Render auto-deploys in 5-10 minutes
```

---

## 🧪 Local Testing (Before Going Live)

### Option 1: Docker Compose (Easiest)

```bash
# Navigate to project
cd e:\MeetWise

# Copy environment template
cp .env.example .env

# Edit .env with your API keys (use any text editor)

# Start everything
docker-compose up --build

# Wait for services to start
# Then visit: http://localhost:3000
```

### Option 2: Start Scripts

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

## 📊 Monitoring Your Deployment

### Render Dashboard
```
1. https://render.com/dashboard
2. Click your service
3. View:
   - Logs (for errors)
   - Environment variables
   - Deployment history
   - Resource usage
```

### API Status
```
Backend: https://meetwise-backend.onrender.com/docs
- Click on each endpoint
- Try them out
- See responses in real-time
```

### Keep Alive (Optional)
```
Free tier sleeps after 15 minutes without requests
Solution: Use UptimeRobot.com (free)
- Create monitor for your URL
- Ping every 30 minutes
- Keeps server awake
```

---

## 🎯 Key Milestones

| Step | Time | Status |
|------|------|--------|
| GitHub setup | 5 min | Ready |
| Get API keys | 10 min | To do |
| Frontend deploy | 5 min | To do |
| Backend deploy | 10 min | To do |
| Testing | 5 min | To do |
| **Total** | **35 min** | In progress |

---

## 🆘 Troubleshooting

### Problem: "Port 3000 already in use"
```bash
# Solution: Kill existing process or change port
docker-compose down
docker-compose up --build
```

### Problem: "Module not found"
```bash
# Solution: Install dependencies
cd backend && pip install -r requirements.txt
cd ../frontend && npm install
```

### Problem: "Build failed on Render"
```
Check Render logs for errors:
1. https://render.com/dashboard
2. Click service
3. View Logs tab
4. Search for "error" or "failed"
```

### Problem: "Deployment takes too long"
```
Free tier can be slow first time (5-15 min)
Subsequent deployments are faster (2-5 min)
Normal behavior - be patient! ⏳
```

### Problem: "CORS errors"
```
1. Check NEXT_PUBLIC_BASE_URL in frontend env
2. Should be: https://meetwise-backend.onrender.com
3. Update on Render dashboard if needed
4. Redeploy frontend
```

---

## 📱 Accessing Your Live Demo

Once deployed, share these links:

```
🌐 Website (Main URL):
https://meetwise-frontend.onrender.com

📚 API Documentation:
https://meetwise-backend.onrender.com/docs

📧 Tell people:
"This is a live demo of MeetWise - 
an AI-powered video conferencing platform
with transcription & summarization"
```

---

## 💰 Cost Summary

| Service | Tier | Cost |
|---------|------|------|
| Render | Starter | FREE (750 hrs/mo) |
| GitHub | Public | FREE |
| Clerk | Hobby | FREE (10K users) |
| Stream | Free | FREE (10K users) |
| Hugging Face | Free | FREE |
| **TOTAL** | | **FREE** 🎉 |

---

## 🎓 Learning Resources

- **Docker:** https://docs.docker.com/get-started
- **Render:** https://render.com/docs
- **Next.js:** https://nextjs.org/docs/getting-started
- **FastAPI:** https://fastapi.tiangolo.com
- **GitHub Actions:** https://docs.github.com/en/actions

---

## ✨ What's Included in Your Deployment

✅ Light/Dark theme system (fully working)
✅ Live video meetings with Stream.io
✅ AI transcription (OpenAI Whisper)
✅ Speaker diarization (pyannote.audio)
✅ Meeting summaries (BART AI)
✅ Recording downloads (MP4 + MP3)
✅ PDF/DOCX export
✅ Responsive design
✅ Authentication (Clerk)
✅ Docker ready
✅ Auto-deploy on push
✅ Free forever (for demo)

---

## 📞 Need Help?

**Common Issues:**
1. API key errors → Check Render environment variables
2. Build fails → Check logs in Render dashboard
3. Site won't load → Wait 30s for cold start, then refresh
4. Features not working → Check backend logs for Python errors

**Resources:**
- GitHub Issues in your repo
- Stack Overflow with [render.com] tag
- Render Support: https://support.render.com

---

**You're all set! Start with Step 1 above and you'll be live in ~30 minutes!** 🚀

