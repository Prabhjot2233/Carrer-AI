# 🎯 Smart Resume-Job Matcher

## Problem Statement
Job seekers waste countless hours applying to positions they're either overqualified or underqualified for. This leads to frustration, rejection, and missed opportunities.

## Solution
An AI-powered platform that analyzes your resume and matches it with **REAL job listings** from live sources, showing you exactly which jobs you're most likely to get hired for.

## ✨ Key Features

### 🎯 Real Job Listings
- ✅ **RemoteOK Integration** - Live remote jobs (no API key needed!)
- ✅ **Adzuna API** - Jobs from 20+ countries (optional)
- ✅ **JSearch API** - Google Jobs data (optional)
- ✅ Real company names, real salaries, real apply links

### 🤖 AI-Powered Matching
- ✅ Analyzes your resume and extracts key qualifications
- ✅ Matches your profile with real jobs using intelligent scoring
- ✅ Shows compatibility percentage for each job (0-100%)
- ✅ Highlights why you're a good fit (or what's missing)

### 📊 Smart Insights
- ✅ **Skill Gap Analysis** - See what skills top jobs require
- ✅ **Career Recommendations** - Learn what to study next
- ✅ **Experience Matching** - Entry/Junior/Mid/Senior level
- ✅ **Visual Statistics** - Beautiful dashboard with your profile

### 🎨 Beautiful UI/UX
- ✅ Animated gradient backgrounds
- ✅ Glassmorphism design effects
- ✅ Smooth hover animations
- ✅ Fully responsive (mobile-friendly)
- ✅ Interactive elements

## 🚀 Quick Start

### Installation

```bash
# Clone or navigate to project
cd /Users/gurdarshansingh/Desktop/Project

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

### Open your browser
Navigate to: `http://localhost:5000`

That's it! The app is already fetching **real jobs from RemoteOK** automatically! 🎉

## 📝 How It Works

1. **Upload Resume** → The app extracts:
   - Name, email, phone
   - Skills (Python, JavaScript, React, etc.)
   - Years of experience
   - Education level

2. **Fetch Real Jobs** → From live sources:
   - RemoteOK (no API key needed)
   - Adzuna (optional - 250 free calls/month)
   - JSearch (optional - 2500 free requests/month)

3. **AI Matching** → Algorithm scores jobs based on:
   - Skill match (50% weight)
   - Experience match (30% weight)
   - Education (10% weight)
   - Text similarity (10% weight)

4. **Results** → You get:
   - Jobs sorted by compatibility (0-100%)
   - Matching vs missing skills
   - Direct links to apply
   - Skill recommendations

## 🎨 Features Showcase

### Real Job Sources
- **RemoteOK**: Live remote jobs updated daily (works out of the box!)
- **Adzuna**: Jobs from Indeed, CareerBuilder, etc.
- **JSearch**: Aggregates from Google Jobs

### Match Scores
- **80-100%** = Excellent Match 🎯 (Apply now!)
- **65-79%** = Great Match ✨ (Strong candidate)
- **50-64%** = Good Match 👍 (Worth applying)
- **35-49%** = Fair Match 🤔 (Learn missing skills)
- **Below 35%** = Low Match ❌ (Significant gaps)

### Skill Recommendations
The app analyzes all matched jobs and tells you:
- Most requested skills you're missing
- How many jobs require each skill
- Priority ranking for learning

## 🔧 Tech Stack

- **Backend**: Python, Flask
- **AI/ML**: Scikit-learn, NLP
- **Resume Parsing**: PyPDF2, pdfplumber, python-docx
- **Job APIs**: RemoteOK, Adzuna, JSearch
- **Frontend**: HTML5, CSS3, JavaScript (Bootstrap 5)
- **Design**: Glassmorphism, CSS animations

## 📁 Project Structure

```
Project/
├── app.py                 # Main Flask application
├── resume_parser.py       # Resume parsing logic
├── job_matcher.py         # AI matching algorithm
├── job_fetcher.py         # Fetch real jobs from APIs
├── config.py              # Configuration management
├── templates/             # HTML templates
│   ├── index.html        # Upload page
│   └── results.html      # Results page
├── static/               # CSS, JS, images
│   ├── css/style.css     # Enhanced styling
│   └── js/app.js         # JavaScript utilities
├── uploads/              # Uploaded resumes
└── requirements.txt      # Python dependencies
```

## 🌟 What Makes This Special

### Real-World Problem Solving
- ✅ Saves users hours of applying to wrong jobs
- ✅ Provides clear career direction
- ✅ Shows actionable skill gaps
- ✅ Uses real, current job listings

### Technical Excellence
- ✅ Multiple API integrations
- ✅ Machine learning for matching
- ✅ Professional architecture
- ✅ Error handling and logging
- ✅ RESTful API endpoints

### User Experience
- ✅ Beautiful, modern design
- ✅ Intuitive interface
- ✅ Fast processing
- ✅ Export/print functionality
- ✅ Mobile responsive

## 🔑 Optional: More Real Jobs (API Keys)

Want even MORE real job listings? Add these FREE APIs:

### Adzuna (250 free calls/month)
1. Sign up: https://developer.adzuna.com/
2. Create app and get API credentials
3. Add to `.env` file

### JSearch (2500 free requests/month)
1. Sign up: https://rapidapi.com/
2. Subscribe to JSearch API (free tier)
3. Add to `.env` file

See `SETUP_REAL_JOBS.md` for detailed instructions.

## 📊 API Comparison

| API | Free Tier | Setup | Quality | Status |
|-----|-----------|-------|---------|--------|
| **RemoteOK** | Unlimited | None | ⭐⭐⭐⭐ | ✅ Active |
| **Adzuna** | 250/month | 5 min | ⭐⭐⭐⭐⭐ | Optional |
| **JSearch** | 2500/month | 5 min | ⭐⭐⭐⭐⭐ | Optional |

## 🎯 Use Cases

- **Job Seekers**: Find positions you're qualified for
- **Career Changers**: Know what skills to learn
- **Students**: Plan your learning path
- **Recruiters**: Screen candidates efficiently

## 🚀 Future Enhancements

- [ ] LinkedIn profile integration
- [ ] Cover letter generator
- [ ] Interview preparation tips
- [ ] Salary insights and negotiation
- [ ] Email alerts for new matching jobs
- [ ] Chrome extension for one-click applications
- [ ] Resume improvement suggestions
- [ ] Skills learning resources

## 📈 Impact

This project demonstrates:
- ✅ Full-stack development
- ✅ API integration skills
- ✅ Machine learning application
- ✅ Real-world problem solving
- ✅ UI/UX design
- ✅ Production-ready code

## 🤝 Contributing

Want to improve the matcher?
1. Add more job sources
2. Improve matching algorithm
3. Add new features
4. Enhance UI/UX

## 📄 License
MIT License

---

**Built with ❤️ to help job seekers find their perfect match!**

*This project solves a real problem by showing you exactly which jobs you're qualified for and what skills to learn next.*
