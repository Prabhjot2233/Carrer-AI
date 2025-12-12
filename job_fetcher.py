import requests
from typing import List, Dict
import random
import os
from datetime import datetime, timedelta
import json

class JobFetcher:
    """Fetch job listings from real sources"""
    
    def __init__(self):
        # Real job APIs
        self.remoteok_api = "https://remoteok.com/api"
        self.adzuna_api = "https://api.adzuna.com/v1/api/jobs"
        self.jsearch_api = "https://jsearch.p.rapidapi.com/search"
        
        # API Keys from environment
        self.adzuna_app_id = os.environ.get('ADZUNA_APP_ID')
        self.adzuna_api_key = os.environ.get('ADZUNA_API_KEY')
        self.rapidapi_key = os.environ.get('RAPIDAPI_KEY')
        
    def fetch_jobs(self, skills: List[str], location: str = "Remote", limit: int = 50) -> List[Dict]:
        """Fetch jobs from multiple real sources"""
        jobs = []
        
        # Priority 1: Try RemoteOK (no API key needed!)
        remoteok_jobs = self._fetch_from_remoteok(skills, limit)
        jobs.extend(remoteok_jobs)
        
        # Priority 2: Try Adzuna if API keys are available
        if self.adzuna_app_id and self.adzuna_api_key:
            adzuna_jobs = self._fetch_from_adzuna(skills, location, limit // 2)
            jobs.extend(adzuna_jobs)
        
        # Priority 3: Try JSearch (RapidAPI) if key available
        if self.rapidapi_key and len(jobs) < limit:
            jsearch_jobs = self._fetch_from_jsearch(skills, location, limit - len(jobs))
            jobs.extend(jsearch_jobs)
        
        # Fallback: Use sample jobs if no real data
        if not jobs:
            print("⚠️  Using sample data. Add API keys for real job listings!")
            jobs = self._generate_sample_jobs(skills, location, limit)
        
        return jobs[:limit]
    
    def _generate_sample_jobs(self, skills: List[str], location: str, limit: int) -> List[Dict]:
        """Generate sample job listings for demonstration"""
        job_titles = [
            "Software Engineer", "Senior Software Engineer", "Full Stack Developer",
            "Backend Developer", "Frontend Developer", "DevOps Engineer",
            "Data Scientist", "Machine Learning Engineer", "Product Manager",
            "UI/UX Designer", "Mobile Developer", "Cloud Architect",
            "Python Developer", "JavaScript Developer", "React Developer"
        ]
        
        companies = [
            "TechCorp", "InnovateLab", "DataDrive", "CloudScale", "AppFactory",
            "CodeCraft", "DevHub", "SmartSystems", "WebWorks", "FutureTech",
            "Digital Dynamics", "Pixel Perfect", "ByteForce", "Neural Networks Inc"
        ]
        
        sample_jobs = []
        
        for i in range(min(limit, 15)):
            # Randomly select skills for job requirements
            num_required_skills = random.randint(3, 7)
            required_skills = random.sample(skills, min(num_required_skills, len(skills)))
            
            # Add some random common skills
            common_extras = ['communication', 'teamwork', 'problem-solving', 'git', 'agile']
            required_skills.extend(random.sample(common_extras, 2))
            
            job = {
                'id': f'job_{i+1}',
                'title': random.choice(job_titles),
                'company': random.choice(companies),
                'location': location if random.random() > 0.3 else random.choice(['New York', 'San Francisco', 'Austin', 'Seattle', 'Remote']),
                'salary_range': f"${random.randint(60, 180)}k - ${random.randint(90, 250)}k",
                'required_skills': required_skills,
                'experience_required': random.choice([0, 1, 2, 3, 5, 7]),
                'description': f"We are looking for a talented {random.choice(job_titles)} to join our team. "
                             f"The ideal candidate will have experience with {', '.join(required_skills[:3])}.",
                'posted_date': f"2025-12-{random.randint(1, 11):02d}",
                'job_type': random.choice(['Full-time', 'Full-time', 'Full-time', 'Contract', 'Part-time']),
                'url': f"https://example.com/jobs/job_{i+1}"
            }
            sample_jobs.append(job)
        
        return sample_jobs
    
    def _fetch_from_remoteok(self, skills: List[str], limit: int) -> List[Dict]:
        """Fetch real jobs from RemoteOK API (no auth required!)"""
        jobs = []
        try:
            # RemoteOK provides free API access
            response = requests.get(
                self.remoteok_api,
                headers={'User-Agent': 'Mozilla/5.0'},
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                
                # Skip first element (it's metadata)
                for job in data[1:limit + 50]:  # Fetch more jobs
                    if not isinstance(job, dict):
                        continue
                    
                    # Extract relevant fields
                    job_skills = []
                    if 'tags' in job:
                        job_skills = [tag.lower() for tag in job['tags'] if isinstance(tag, str)]
                    
                    # Include all tech jobs (removed strict filtering)
                    # The matching algorithm will rank them by relevance
                    formatted_job = {
                        'id': job.get('id', f"remoteok_{len(jobs)}"),
                        'title': job.get('position', 'Unknown Position'),
                        'company': job.get('company', 'Unknown Company'),
                        'location': job.get('location', 'Remote'),
                        'salary_range': self._format_salary(job.get('salary_min'), job.get('salary_max')),
                        'required_skills': job_skills[:10],
                        'experience_required': self._estimate_experience_from_text(
                            job.get('description', '')
                        ),
                        'description': (job.get('description', '')[:300] + '...') if job.get('description') else 'No description available',
                        'posted_date': job.get('date', datetime.now().strftime('%Y-%m-%d')),
                        'job_type': 'Full-time',
                        'url': job.get('url', f"https://remoteok.com/remote-jobs/{job.get('id', '')}").replace('remoteOK.com', 'remoteok.com'),
                        'source': 'RemoteOK'
                    }
                    jobs.append(formatted_job)
                    
                    if len(jobs) >= limit:
                        break
                
                print(f"✅ Fetched {len(jobs)} real jobs from RemoteOK")
        except Exception as e:
            print(f"❌ Error fetching from RemoteOK: {e}")
        
        return jobs
    
    def _fetch_from_adzuna(self, skills: List[str], location: str, limit: int) -> List[Dict]:
        """Fetch jobs from Adzuna API"""
        jobs = []
        try:
            # Adzuna supports multiple countries
            country = 'us'  # Can be made dynamic
            query = ' OR '.join(skills[:3])  # Use top skills
            
            url = f"{self.adzuna_api}/{country}/search/1"
            params = {
                'app_id': self.adzuna_app_id,
                'app_key': self.adzuna_api_key,
                'results_per_page': limit,
                'what': query,
                'where': location,
                'content-type': 'application/json'
            }
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                for job in data.get('results', []):
                    formatted_job = {
                        'id': job.get('id', f"adzuna_{len(jobs)}"),
                        'title': job.get('title', 'Unknown Position'),
                        'company': job.get('company', {}).get('display_name', 'Unknown Company'),
                        'location': job.get('location', {}).get('display_name', location),
                        'salary_range': self._format_salary(
                            job.get('salary_min'),
                            job.get('salary_max')
                        ),
                        'required_skills': self._extract_skills_from_description(
                            job.get('description', ''),
                            skills
                        ),
                        'experience_required': self._estimate_experience_from_text(
                            job.get('description', '')
                        ),
                        'description': (job.get('description', '')[:300] + '...'),
                        'posted_date': job.get('created', datetime.now().strftime('%Y-%m-%d')),
                        'job_type': job.get('contract_time', 'Full-time'),
                        'url': job.get('redirect_url', '#'),
                        'source': 'Adzuna'
                    }
                    jobs.append(formatted_job)
                
                print(f"✅ Fetched {len(jobs)} jobs from Adzuna")
        except Exception as e:
            print(f"❌ Error fetching from Adzuna: {e}")
        
        return jobs
    
    def _fetch_from_jsearch(self, skills: List[str], location: str, limit: int) -> List[Dict]:
        """Fetch jobs from JSearch API (RapidAPI)"""
        jobs = []
        try:
            query = ' '.join(skills[:3])  # Top skills as search query
            
            headers = {
                'X-RapidAPI-Key': self.rapidapi_key,
                'X-RapidAPI-Host': 'jsearch.p.rapidapi.com'
            }
            
            params = {
                'query': query,
                'page': '1',
                'num_pages': '1',
                'date_posted': 'month'
            }
            
            response = requests.get(
                self.jsearch_api,
                headers=headers,
                params=params,
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                
                for job in data.get('data', [])[:limit]:
                    formatted_job = {
                        'id': job.get('job_id', f"jsearch_{len(jobs)}"),
                        'title': job.get('job_title', 'Unknown Position'),
                        'company': job.get('employer_name', 'Unknown Company'),
                        'location': job.get('job_city', location),
                        'salary_range': self._format_salary(
                            job.get('job_min_salary'),
                            job.get('job_max_salary')
                        ),
                        'required_skills': self._extract_skills_from_description(
                            job.get('job_description', ''),
                            skills
                        ),
                        'experience_required': self._estimate_experience_from_text(
                            job.get('job_description', '')
                        ),
                        'description': (job.get('job_description', '')[:300] + '...'),
                        'posted_date': job.get('job_posted_at_datetime_utc', '').split('T')[0],
                        'job_type': job.get('job_employment_type', 'Full-time'),
                        'url': job.get('job_apply_link', '#'),
                        'source': 'JSearch'
                    }
                    jobs.append(formatted_job)
                
                print(f"✅ Fetched {len(jobs)} jobs from JSearch")
        except Exception as e:
            print(f"❌ Error fetching from JSearch: {e}")
        
        return jobs
    
    def _format_salary(self, min_salary, max_salary) -> str:
        """Format salary range"""
        if min_salary and max_salary:
            return f"${int(min_salary/1000)}k - ${int(max_salary/1000)}k"
        elif min_salary:
            return f"${int(min_salary/1000)}k+"
        elif max_salary:
            return f"Up to ${int(max_salary/1000)}k"
        return "Salary not specified"
    
    def _extract_skills_from_description(self, description: str, user_skills: List[str]) -> List[str]:
        """Extract relevant skills from job description"""
        description_lower = description.lower()
        found_skills = []
        
        # Common tech skills to look for
        all_skills = user_skills + [
            'python', 'java', 'javascript', 'react', 'node', 'sql', 'aws',
            'docker', 'kubernetes', 'git', 'agile', 'api', 'rest', 'graphql'
        ]
        
        for skill in all_skills:
            if skill.lower() in description_lower:
                found_skills.append(skill)
        
        return list(set(found_skills))[:10]
    
    def _estimate_experience_from_text(self, text: str) -> int:
        """Estimate required experience from job description"""
        text_lower = text.lower()
        
        if 'senior' in text_lower or '7+ years' in text_lower or '8+ years' in text_lower:
            return 7
        elif 'mid-level' in text_lower or '3+ years' in text_lower or '5+ years' in text_lower:
            return 3
        elif 'junior' in text_lower or '1+ years' in text_lower or '2+ years' in text_lower:
            return 1
        elif 'entry' in text_lower or 'graduate' in text_lower:
            return 0
        
        return 2  # Default
