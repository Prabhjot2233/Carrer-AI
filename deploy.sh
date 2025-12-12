#!/bin/bash

# 🚀 Quick Deployment Script for CareerMatch AI

echo "================================================"
echo "🚀 CareerMatch AI - Deployment Setup"
echo "================================================"
echo ""

# Check if git is initialized
if [ ! -d .git ]; then
    echo "📦 Initializing Git repository..."
    git init
    git add .
    git commit -m "Initial commit - CareerMatch AI Resume Job Matcher"
    git branch -M main
    echo "✅ Git initialized"
    echo ""
    echo "⚠️  Next steps:"
    echo "   1. Create a repository on GitHub"
    echo "   2. Run: git remote add origin YOUR_REPO_URL"
    echo "   3. Run: git push -u origin main"
else
    echo "✅ Git already initialized"
fi

echo ""
echo "================================================"
echo "📋 Deployment Options Available:"
echo "================================================"
echo ""
echo "1. 🟢 Render.com (Recommended - FREE)"
echo "   → Go to: https://render.com"
echo "   → Click 'New +' → 'Web Service'"
echo "   → Connect GitHub and deploy!"
echo ""
echo "2. 🟣 Heroku"
echo "   → Run: heroku create careermatch-ai"
echo "   → Run: git push heroku main"
echo ""
echo "3. 🔵 Railway.app"
echo "   → Go to: https://railway.app"
echo "   → Click 'Deploy from GitHub'"
echo ""
echo "4. 🟡 Vercel"
echo "   → Run: npm i -g vercel"
echo "   → Run: vercel"
echo ""
echo "================================================"
echo "✅ Your app is ready to deploy!"
echo "================================================"
echo ""
echo "📖 Full instructions in: DEPLOYMENT.md"
echo ""
