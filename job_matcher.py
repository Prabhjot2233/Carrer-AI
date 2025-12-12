from typing import Dict, List
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class JobMatcher:
    """Match resume profiles with job listings using AI/ML techniques"""
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer()
    
    def match_jobs(self, profile: Dict, jobs: List[Dict]) -> List[Dict]:
        """Match profile with jobs and return sorted by compatibility"""
        matched_jobs = []
        
        for job in jobs:
            score = self._calculate_match_score(profile, job)
            match_details = self._get_match_details(profile, job)
            
            job_with_score = job.copy()
            job_with_score['match_score'] = score
            job_with_score['match_details'] = match_details
            job_with_score['match_category'] = self._get_match_category(score)
            
            matched_jobs.append(job_with_score)
        
        # Sort by match score (highest first)
        matched_jobs.sort(key=lambda x: x['match_score'], reverse=True)
        
        return matched_jobs
    
    def _calculate_match_score(self, profile: Dict, job: Dict) -> float:
        """Calculate compatibility score between profile and job (0-100)"""
        score = 0.0
        
        # 1. Skills match (50% weight)
        profile_skills = set(s.lower() for s in profile['skills'])
        required_skills = set(s.lower() for s in job['required_skills'])
        
        if required_skills:
            skills_match = len(profile_skills & required_skills) / len(required_skills)
            score += skills_match * 50
        
        # 2. Experience match (30% weight)
        experience_diff = abs(profile['experience_years'] - job['experience_required'])
        if experience_diff == 0:
            score += 30
        elif experience_diff <= 1:
            score += 25
        elif experience_diff <= 2:
            score += 20
        elif experience_diff <= 3:
            score += 10
        
        # 3. Education match (10% weight)
        if profile['education']:
            score += 10
        
        # 4. Text similarity (10% weight)
        text_similarity = self._calculate_text_similarity(
            profile['raw_text'],
            job['description']
        )
        score += text_similarity * 10
        
        return min(round(score, 1), 100)  # Cap at 100
    
    def _calculate_text_similarity(self, text1: str, text2: str) -> float:
        """Calculate cosine similarity between two texts"""
        try:
            vectors = self.vectorizer.fit_transform([text1, text2])
            similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
            return similarity
        except:
            return 0.0
    
    def _get_match_details(self, profile: Dict, job: Dict) -> Dict:
        """Get detailed match information"""
        profile_skills = set(s.lower().strip() for s in profile['skills'])
        required_skills = set(s.lower().strip() for s in job['required_skills'])
        
        matching_skills = sorted(list(profile_skills & required_skills))
        missing_skills = sorted(list(required_skills - profile_skills))
        extra_skills = sorted(list(profile_skills - required_skills))[:10]  # Limit to 10
        
        return {
            'matching_skills': matching_skills,
            'missing_skills': missing_skills,
            'extra_skills': extra_skills,
            'experience_match': self._get_experience_match_text(
                profile['experience_years'],
                job['experience_required']
            )
        }
    
    def _get_experience_match_text(self, profile_exp: int, required_exp: int) -> str:
        """Get human-readable experience match text"""
        if profile_exp >= required_exp:
            if profile_exp - required_exp <= 1:
                return "Perfect match"
            else:
                return f"You have {profile_exp - required_exp} extra years"
        else:
            return f"You need {required_exp - profile_exp} more years"
    
    def _get_match_category(self, score: float) -> str:
        """Categorize match score"""
        if score >= 80:
            return "Excellent Match 🎯"
        elif score >= 65:
            return "Great Match ✨"
        elif score >= 50:
            return "Good Match 👍"
        elif score >= 35:
            return "Fair Match 🤔"
        else:
            return "Low Match ❌"
    
    def suggest_improvements(self, profile: Dict, target_jobs: List[Dict]) -> Dict:
        """Suggest skills to learn based on target jobs"""
        all_required_skills = set()
        profile_skills = set(s.lower() for s in profile['skills'])
        
        for job in target_jobs:
            all_required_skills.update(s.lower() for s in job['required_skills'])
        
        missing_skills = all_required_skills - profile_skills
        
        # Count frequency of missing skills
        skill_frequency = {}
        for job in target_jobs:
            for skill in job['required_skills']:
                skill_lower = skill.lower()
                if skill_lower in missing_skills:
                    skill_frequency[skill_lower] = skill_frequency.get(skill_lower, 0) + 1
        
        # Sort by frequency
        sorted_skills = sorted(skill_frequency.items(), key=lambda x: x[1], reverse=True)
        
        return {
            'top_missing_skills': [skill for skill, freq in sorted_skills[:10]],
            'skill_frequency': dict(sorted_skills[:10])
        }
