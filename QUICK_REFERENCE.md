# MeetWise - Quick Reference Card

## 📌 One-Page Deployment Guide

### GITHUB SETUP (5 min)
```bash
cd e:\MeetWise
git init
git add .
git commit -m "Initial: MeetWise"
git branch -M main
git remote add origin https://github.com/USERNAME/meetwise.git
git push -u origin main
```

### API KEYS NEEDED (15 min)
- [ ] **Clerk** → https://dashboard.clerk.com
  - Get: `NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY`
  - Get: `CLERK_SECRET_KEY`

- [ ] **Stream.io** → https://dashboard.getstream.io
  - Get: `NEXT_PUBLIC_STREAM_API_KEY`
  - Get: `STREAM_SECRET_KEY`

- [ ] **Hugging Face** → https://huggingface.co/settings/tokens
  - Get: `HF_TOKEN`

- [ ] **OpenAI** (Optional) → https://platform.openai.com/api-keys
  - Get: `OPENAI_API_KEY`

### LOCAL TEST (10 min)
```bash
cp .env.example .env
# Edit .env with your keys
docker-compose up --build
# Visit: http://localhost:3000
```

### RENDER DEPLOYMENT (20 min)

**Frontend Service:**
```
https://render.com → New Web Service
Name: meetwise-frontend
Environment: Node
Root Dir: frontend
Build: npm install && npm run build
Start: npm start
Environment Variables:
  NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=your_key
  CLERK_SECRET_KEY=your_secret
  NEXT_PUBLIC_STREAM_API_KEY=your_stream_key
  STREAM_SECRET_KEY=your_stream_secret
  NEXT_PUBLIC_BASE_URL=https://meetwise-backend.onrender.com
```

**Backend Service:**
```
https://render.com → New Web Service
Name: meetwise-backend
Environment: Python
Root Dir: backend
Build: pip install -r requirements.txt
Start: uvicorn app:app --host 0.0.0.0 --port 10000
Environment Variables:
  HF_TOKEN=your_token
  PORT=10000
  PYTHONUNBUFFERED=1
```

### VERIFY (5 min)
- [ ] Frontend loads: https://meetwise-frontend.onrender.com
- [ ] Can sign in with Clerk
- [ ] Can create meeting
- [ ] Backend API: https://meetwise-backend.onrender.com/docs
- [ ] Theme toggle works
- [ ] Recording downloads work

---

## 🔑 Environment Variables Quick Map

| Use | Key | Where to Find |
|-----|-----|---------------|
| Frontend Auth | `NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY` | Clerk Dashboard |
| Backend Auth | `CLERK_SECRET_KEY` | Clerk Dashboard |
| Frontend Video | `NEXT_PUBLIC_STREAM_API_KEY` | Stream.io Dashboard |
| Backend Video | `STREAM_SECRET_KEY` | Stream.io Dashboard |
| Diarization | `HF_TOKEN` | Hugging Face Settings |
| AI Summary | `OPENAI_API_KEY` | OpenAI Dashboard |
| Backend URL | `NEXT_PUBLIC_BASE_URL` | Your Render backend URL |

---

## 📁 Important Files

| File | Purpose | Status |
|------|---------|--------|
| `.env.example` | Config template (commit this) | ✅ Ready |
| `.env` | Your actual keys (DON'T commit) | Create yourself |
| `docker-compose.yml` | Local dev environment | ✅ Ready |
| `backend/Dockerfile` | Backend container | ✅ Ready |
| `frontend/Dockerfile` | Frontend container | ✅ Ready |
| `.github/workflows/test-and-build.yml` | CI/CD pipeline | ✅ Ready |

---

## 🚀 Auto-Deploy Workflow

```
You: git push origin main
      ↓
GitHub: Receives code
      ↓
GitHub Actions: Tests & builds
      ↓
Render: Auto-deploys
      ↓
Your Site: Updated! ✅
```

---

## ⏱️ Timeline

| Phase | Time |
|-------|------|
| GitHub setup | 5 min |
| Get API keys | 15 min |
| Local test | 10 min |
| Render deploy | 20 min |
| Verify | 5 min |
| **TOTAL** | **55 min** |

---

## 🎯 Success Indicators

✅ GitHub repo created
✅ Code pushed to main branch
✅ API keys obtained
✅ .env file created locally
✅ docker-compose up works
✅ Render frontend deployed
✅ Render backend deployed
✅ Website loads at https://meetwise-frontend.onrender.com
✅ Can sign in
✅ Can create meeting
✅ Theme toggle works
✅ Recording downloads work

---

## 🆘 Common Issues

| Problem | Solution |
|---------|----------|
| "Port 3000 in use" | `docker-compose down` then restart |
| "Module not found" | `npm install` and `pip install -r requirements.txt` |
| "Clerk won't work" | Check CLERK_SECRET_KEY in .env |
| "Video won't load" | Check STREAM_API_KEY in .env |
| "Render deploy failed" | Check Render logs for error message |
| "CORS error" | Verify NEXT_PUBLIC_BASE_URL points to backend URL |

---

## 💾 Save These URLs

**After deployment, bookmark these:**
- Frontend: https://meetwise-frontend.onrender.com
- Backend API: https://meetwise-backend.onrender.com
- API Docs: https://meetwise-backend.onrender.com/docs

---

## 🔄 Updating Code

```bash
# Make changes locally
# Test: docker-compose up
# Deploy:
git add .
git commit -m "Update: description"
git push origin main

# Render auto-deploys in 5-10 minutes!
```

---

## 💡 Pro Tips

1. **Keep secrets safe** - Only `.env.example` goes to GitHub
2. **Test locally first** - Use docker-compose before pushing
3. **Watch Render logs** - https://render.com/dashboard for errors
4. **Free tier is slow** - First request takes 30s, then fast
5. **Auto-deploy works** - Push to main, Render deploys automatically

---

## 📚 Full Guides

For detailed instructions, see:
- `DEPLOYMENT_GUIDE.md` - Complete reference
- `QUICK_DEPLOY_CHECKLIST.md` - Step-by-step checklist
- `ENV_SETUP_GUIDE.md` - Environment setup details
- `DEPLOYMENT_SUMMARY.md` - Full overview

---

**Ready? Start with GitHub setup above!** 🚀

Time to live: ~1 hour ⏱️

