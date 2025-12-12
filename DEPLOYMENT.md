# 🚀 CareerMatch AI - Deployment Guide

Your application is ready to deploy! Here are your options:

---

## Option 1: Render.com (Recommended - FREE)

**Steps:**
1. Create account at [render.com](https://render.com)
2. Click "New +" → "Web Service"
3. Connect your GitHub repository
4. Configure:
   - **Name**: careermatch-ai
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT --workers 4 --timeout 120`
5. Add Environment Variables:
   - `FLASK_ENV` = `production`
   - `SECRET_KEY` = (auto-generate)
6. Click "Create Web Service"

**Benefits**: 
- ✅ Free tier with 750 hours/month
- ✅ Automatic HTTPS
- ✅ Auto-deploy on Git push
- ✅ Easy to use

---

## Option 2: Heroku

**Steps:**
1. Install Heroku CLI: `brew install heroku/brew/heroku`
2. Login: `heroku login`
3. Create app: `heroku create careermatch-ai`
4. Deploy:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push heroku main
   ```
5. Set environment variables:
   ```bash
   heroku config:set FLASK_ENV=production
   heroku config:set SECRET_KEY=$(python -c 'import secrets; print(secrets.token_hex(16))')
   ```

**Files included**: `Procfile`, `runtime.txt`, `requirements.txt`

---

## Option 3: Railway.app (Easiest - FREE)

**Steps:**
1. Go to [railway.app](https://railway.app)
2. Click "Start a New Project"
3. Select "Deploy from GitHub repo"
4. Choose your repository
5. Railway auto-detects everything!

**Benefits**:
- ✅ $5 free credit/month
- ✅ Zero configuration needed
- ✅ Automatic deployments

---

## Option 4: PythonAnywhere (Simple)

**Steps:**
1. Create free account at [pythonanywhere.com](https://www.pythonanywhere.com)
2. Upload your project files
3. Create virtual environment
4. Configure WSGI file to point to your app
5. Reload web app

---

## Option 5: Vercel (with Serverless)

**Steps:**
1. Install Vercel CLI: `npm i -g vercel`
2. Run `vercel` in project directory
3. Follow prompts

**Note**: Requires creating `vercel.json` configuration

---

## Quick GitHub Setup (Required for most platforms)

```bash
cd /Users/gurdarshansingh/Desktop/Project
git init
git add .
git commit -m "Initial commit - CareerMatch AI"
git branch -M main
git remote add origin YOUR_GITHUB_REPO_URL
git push -u origin main
```

---

## Environment Variables Needed

For production deployment, set these:

```bash
FLASK_ENV=production
SECRET_KEY=your-secret-key-here
```

Optional (for real job APIs):
```bash
ADZUNA_APP_ID=your-adzuna-id
ADZUNA_API_KEY=your-adzuna-key
RAPIDAPI_KEY=your-rapidapi-key
```

---

## 🎯 My Recommendation

**Start with Render.com**:
1. Free forever
2. Easy setup (5 minutes)
3. Professional domain
4. Automatic HTTPS
5. No credit card required

Would you like me to help you set up GitHub and deploy to Render.com?
