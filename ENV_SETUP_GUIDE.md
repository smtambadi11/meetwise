# MeetWise - Environment Variables Setup Guide

## 📋 What Are Environment Variables?

Environment variables are sensitive settings stored **outside** your code:
- API keys (secrets - never commit to GitHub!)
- URLs and endpoints
- Configuration flags
- Tokens and credentials

---

## 🔑 Required API Keys

### 1. Clerk (Authentication) - REQUIRED ✅

**Why:** User sign-in/sign-up system

**Steps:**
```
1. Go to https://dashboard.clerk.com
2. Create an account or sign in
3. Click "Create Application"
4. Choose: GitHub, Google, or Email (choose based on preference)
5. Enter application name: "MeetWise"
6. Click "Create"
7. You'll see your keys on the page:
   - NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY (public, ok to share)
   - CLERK_SECRET_KEY (SECRET - never commit!)
```

**Copy these values:**
- `NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY`
- `CLERK_SECRET_KEY`

---

### 2. Stream.io (Video API) - REQUIRED ✅

**Why:** Video conferencing and meeting management

**Steps:**
```
1. Go to https://dashboard.getstream.io
2. Create account or sign in
3. Click "Create App"
4. Choose name: "meetwise"
5. Select: Development
6. Click "Create"
7. You'll see:
   - API Key (public)
   - API Secret (SECRET!)
```

**Copy these values:**
- `NEXT_PUBLIC_STREAM_API_KEY`
- `STREAM_SECRET_KEY`

---

### 3. Hugging Face Token - REQUIRED ✅

**Why:** Speaker diarization (identifying who speaks when)

**Steps:**
```
1. Go to https://huggingface.co
2. Create account or sign in (with GitHub is easiest)
3. Click your profile → Settings
4. Left sidebar → Access Tokens
5. Click "New token"
6. Name: "MeetWise"
7. Type: Read (this is enough)
8. Click "Generate token"
9. Copy the full token
```

**Copy this value:**
- `HF_TOKEN`

---

### 4. OpenAI API (Optional) 🔧

**Why:** Future integration for advanced summaries

**Steps:**
```
1. Go to https://platform.openai.com
2. Create account or sign in
3. Left sidebar → API keys
4. Click "Create new secret key"
5. Name: "MeetWise"
6. Copy the key (shows only once!)
```

**Copy this value (optional):**
- `OPENAI_API_KEY`

---

## 🛠️ Local Development Setup

### Step 1: Create .env File

```bash
cd e:\MeetWise

# Copy the template
cp .env.example .env

# Now edit .env with your keys
# Use any text editor (Notepad, VS Code, etc.)
```

### Step 2: Fill in Your Keys

Open `e:\MeetWise\.env` and fill in these values:

```env
# Frontend - FROM CLERK
NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=your_clerk_publishable_key_here

# Backend - FROM CLERK  
CLERK_SECRET_KEY=your_clerk_secret_key_here

# Frontend - FROM STREAM.IO
NEXT_PUBLIC_STREAM_API_KEY=your_stream_api_key_here

# Backend - FROM STREAM.IO
STREAM_SECRET_KEY=your_stream_secret_key_here

# Backend - FROM HUGGING FACE
HF_TOKEN=your_hugging_face_token_here

# Backend - FROM OPENAI (OPTIONAL)
OPENAI_API_KEY=your_openai_api_key_here

# For local development
NEXT_PUBLIC_BASE_URL=http://localhost:8000
DATABASE_URL=postgres://user:password@localhost:5432/meetwise
```

### Step 3: Create .env.local for Frontend

Create `frontend/.env.local`:

```env
NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=your_key
CLERK_SECRET_KEY=your_secret
NEXT_PUBLIC_STREAM_API_KEY=your_stream_key
STREAM_SECRET_KEY=your_stream_secret
NEXT_PUBLIC_BASE_URL=http://localhost:8000
```

### Step 4: Test Locally

```bash
# Using Docker (easiest)
docker-compose up --build

# Or using start scripts:
# Windows:
./start.bat

# Mac/Linux:
./start.sh
```

---

## ☁️ Render.com Deployment Setup

### Step 1: Frontend Environment Variables

On Render dashboard for frontend service:
```
Settings → Environment → Add Variable
```

Add these:
```
NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY = [your_key]
CLERK_SECRET_KEY = [your_secret]
NEXT_PUBLIC_STREAM_API_KEY = [your_stream_key]
STREAM_SECRET_KEY = [your_stream_secret]
NEXT_PUBLIC_BASE_URL = https://meetwise-backend.onrender.com
```

### Step 2: Backend Environment Variables

On Render dashboard for backend service:
```
Settings → Environment → Add Variable
```

Add these:
```
HF_TOKEN = [your_hugging_face_token]
OPENAI_API_KEY = [your_openai_key] (optional)
PORT = 10000
PYTHONUNBUFFERED = 1
```

### Step 3: Redeploy

- Click "Manual Deploy"
- Wait for new deployment
- Test your site!

---

## 🔐 Security Best Practices

### ❌ NEVER DO THIS:
```bash
# DON'T commit .env to GitHub!
git add .env          # ❌ WRONG
git add .env.local    # ❌ WRONG
git add CLERK_SECRET_KEY=xxx  # ❌ WRONG
```

### ✅ DO THIS INSTEAD:
```bash
# Only commit the template
git add .env.example  # ✅ CORRECT

# Keep actual secrets local
echo ".env" >> .gitignore
echo ".env.local" >> .gitignore
echo ".env.*.local" >> .gitignore
```

### 🔒 If You Accidentally Committed a Secret:

```bash
# IMMEDIATELY regenerate that key!
# Example: If you committed CLERK_SECRET_KEY:
# 1. Go to Clerk dashboard
# 2. Regenerate the secret key
# 3. Update your .env files
# 4. Redeploy

# The old key is now useless even if someone finds it
```

---

## 🧪 Verifying Your Setup

### Local Testing

```bash
# Start services
docker-compose up --build

# Test in browser
# Frontend: http://localhost:3000
# Try to sign in with Clerk ← if this works, Clerk key is correct

# Backend API docs
# http://localhost:8000/docs
```

### Production Testing (Render)

```
1. Visit https://meetwise-frontend.onrender.com
2. Should show sign-in page
3. Try signing in
4. Should create meeting successfully
5. Check https://meetwise-backend.onrender.com/docs
   - Should show API documentation
```

### Common Errors & Fixes

| Error | Cause | Fix |
|-------|-------|-----|
| "Clerk key is missing" | Not in .env | Add to .env and restart |
| "Invalid API key" | Wrong key copied | Copy again from Clerk |
| "CORS error" | Wrong BASE_URL | Check NEXT_PUBLIC_BASE_URL |
| "Stream video won't load" | Stream key invalid | Verify Stream.io key |
| "Transcription fails" | Missing HF_TOKEN | Add Hugging Face token |

---

## 📝 Environment Variable Reference

### Frontend Variables

| Variable | Purpose | Example | Required |
|----------|---------|---------|----------|
| `NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY` | Auth public key | `pk_test_...` | ✅ Yes |
| `CLERK_SECRET_KEY` | Auth secret key | `sk_test_...` | ✅ Yes |
| `NEXT_PUBLIC_STREAM_API_KEY` | Video API key | `xxx123yyy` | ✅ Yes |
| `STREAM_SECRET_KEY` | Video API secret | `xxx123yyy` | ✅ Yes |
| `NEXT_PUBLIC_BASE_URL` | Backend URL | `http://localhost:8000` or `https://...onrender.com` | ✅ Yes |

### Backend Variables

| Variable | Purpose | Example | Required |
|----------|---------|---------|----------|
| `HF_TOKEN` | Speaker diarization | `hf_xxxxx...` | ✅ Yes |
| `OPENAI_API_KEY` | GPT integration | `sk-...` | ❌ No |
| `PORT` | Server port | `10000` or `8000` | ⚠️ On Render: 10000 |
| `PYTHONUNBUFFERED` | Python output | `1` | ⚠️ On Render only |

---

## 🔄 Updating Environment Variables

### Local (.env file)
```bash
# 1. Edit the file
nano .env  # or use any editor

# 2. Save changes

# 3. Restart services
docker-compose down
docker-compose up --build
```

### Production (Render)
```
1. Go to Render dashboard
2. Select service
3. Settings → Environment
4. Edit variable
5. Save
6. Service auto-redeploys
```

---

## 🆘 Troubleshooting

### "Cannot find module"

```bash
# Install dependencies
cd frontend && npm install
cd ../backend && pip install -r requirements.txt
```

### "Port already in use"

```bash
# Stop all containers
docker-compose down

# Or on Windows, kill the process:
netstat -ano | findstr :3000  # Find PID
taskkill /PID <pid> /F  # Kill it
```

### "Env variables not loading"

```bash
# Check .env exists
ls .env  # or dir .env on Windows

# Check syntax (no spaces around =)
# CORRECT: KEY=value
# WRONG: KEY = value

# Restart services
docker-compose restart
```

### API Keys Not Working

```bash
# 1. Check you copied the FULL key (no truncation)
# 2. Check no extra spaces at start/end
# 3. Check you're using the correct environment:
#    - Test vs Production
#    - USA vs EU
# 4. Regenerate the key and try again
```

---

## 📚 Additional Resources

- **Clerk Docs:** https://clerk.com/docs
- **Stream.io Docs:** https://getstream.io/video/docs
- **Hugging Face:** https://huggingface.co/docs
- **OpenAI API:** https://platform.openai.com/docs
- **Environment Variables:** https://12factor.net/config

---

## ✅ Setup Checklist

- [ ] Created Clerk account and app
- [ ] Copied Clerk keys to .env
- [ ] Created Stream.io account and app
- [ ] Copied Stream.io keys to .env
- [ ] Created Hugging Face token
- [ ] Copied HF token to .env
- [ ] Created .env file in project root
- [ ] Created .env.local in frontend/ folder
- [ ] Tested locally with docker-compose
- [ ] Created Render account
- [ ] Added env vars to Render frontend service
- [ ] Added env vars to Render backend service
- [ ] Tested Render deployment
- [ ] Verified theme system works
- [ ] Verified sign-in works
- [ ] Verified meeting creation works
- [ ] Shared deployment link!

---

**You're ready to deploy!** 🚀

Once all env vars are set:
1. Push to GitHub
2. Render auto-deploys
3. Your site is LIVE! 🎉

