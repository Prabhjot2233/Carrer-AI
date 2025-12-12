# 🚀 Vercel Deployment Guide for CareerMatch AI

## Prerequisites

1. **Node.js & npm** installed
2. **Git** repository initialized (✅ Already done!)
3. **Vercel account** (free)

---

## 📦 Step-by-Step Deployment

### 1. Install Vercel CLI

```bash
npm install -g vercel
```

### 2. Login to Vercel

```bash
vercel login
```

Choose your preferred login method (GitHub, GitLab, Bitbucket, or Email)

### 3. Push to GitHub (Required)

```bash
# Create a new repository on GitHub.com first, then:
git remote add origin https://github.com/YOUR_USERNAME/careermatch-ai.git
git branch -M main
git push -u origin main
```

### 4. Deploy to Vercel

#### Option A: CLI Deployment (Quick)

```bash
cd /Users/gurdarshansingh/Desktop/Project
vercel
```

Follow the prompts:
- Set up and deploy? **Yes**
- Which scope? Select your account
- Link to existing project? **No**
- What's your project's name? **careermatch-ai**
- In which directory is your code located? **.**
- Want to override settings? **No**

Your app will deploy! 🎉

#### Option B: Dashboard Deployment (Easier)

1. Go to [vercel.com/dashboard](https://vercel.com/dashboard)
2. Click **"Add New..."** → **"Project"**
3. Import your GitHub repository
4. Vercel auto-detects settings
5. Click **"Deploy"**

---

## ⚙️ Configuration (Auto-detected)

Vercel will use:
- **Framework**: Other (Flask)
- **Build Command**: None (serverless)
- **Output Directory**: None
- **Install Command**: `pip install -r requirements.txt`

### Environment Variables

Add in Vercel Dashboard → Project → Settings → Environment Variables:

```
SECRET_KEY = (auto-generate a secure key)
FLASK_ENV = production
```

---

## 🔧 Important Notes

### File Uploads
⚠️ **Vercel serverless has a 4.5MB body size limit**

For production with large file uploads, consider:
1. **Vercel + AWS S3** for file storage
2. **Render.com** (no file size limits)
3. **Railway.app** (persistent storage)

### Storage
- Vercel is serverless (no persistent storage)
- Uploaded files won't persist between requests
- Consider using cloud storage (S3, Cloudinary) for production

---

## 📊 Deployment URLs

After deployment, you'll get:
- **Production**: `https://careermatch-ai.vercel.app`
- **Preview**: Unique URL for each Git push
- **Development**: Local testing with `vercel dev`

---

## 🚀 Continuous Deployment

Once connected to GitHub:
- Every push to `main` → Production deploy
- Every pull request → Preview deploy
- Automatic HTTPS/SSL
- Global CDN

---

## 🛠️ Useful Commands

```bash
# Deploy to production
vercel --prod

# Deploy to preview
vercel

# Run local development
vercel dev

# View logs
vercel logs

# List deployments
vercel ls

# Remove deployment
vercel rm careermatch-ai
```

---

## 🎯 Alternative: Deploy via Vercel Dashboard

If you prefer GUI over CLI:

1. **Push to GitHub** (done ✅)
2. Go to [vercel.com](https://vercel.com)
3. Click **"New Project"**
4. **Import** your GitHub repo
5. Click **"Deploy"**

That's it! 🎉

---

## ⚠️ Troubleshooting

### Issue: Build fails
- Check Python version in logs
- Ensure all dependencies in `requirements.txt`

### Issue: 413 Payload Too Large
- Resume files too big for Vercel
- Use Render.com or Railway instead

### Issue: Files not uploading
- Serverless = no persistent storage
- Need cloud storage integration

---

## 🎊 Success!

Once deployed:
- ✅ Live at `https://YOUR-APP.vercel.app`
- ✅ Automatic HTTPS
- ✅ Global CDN
- ✅ Auto-deploy on Git push
- ✅ Free hosting forever

---

## 📞 Next Steps

1. Add custom domain (optional)
2. Configure analytics
3. Set up monitoring
4. Add environment variables

---

**Ready to deploy? Run:**

```bash
vercel
```

🚀 **Let's go!**
