import PyPDF2
import docx
import pdfplumber
import re
from typing import Dict, List

class ResumeParser:
    """Parse resume files and extract structured information"""
    
    def __init__(self):
        # Common skills to look for
        self.common_skills = {
            'programming': ['python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'go', 'rust', 
                          'typescript', 'php', 'swift', 'kotlin', 'scala', 'r'],
            'web': ['html', 'css', 'react', 'angular', 'vue', 'node.js', 'express', 'django', 
                   'flask', 'fastapi', 'next.js', 'tailwind'],
            'database': ['sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch', 
                        'dynamodb', 'firebase'],
            'cloud': ['aws', 'azure', 'gcp', 'docker', 'kubernetes', 'terraform', 'jenkins'],
            'data': ['pandas', 'numpy', 'scikit-learn', 'tensorflow', 'pytorch', 'keras', 
                    'tableau', 'power bi'],
            'mobile': ['android', 'ios', 'react native', 'flutter', 'swift', 'kotlin'],
            'other': ['git', 'agile', 'scrum', 'jira', 'api', 'rest', 'graphql', 'ci/cd']
        }
    
    def parse(self, filepath: str) -> Dict:
        """Parse resume and return structured data"""
        text = self._extract_text(filepath)
        
        profile = {
            'name': self._extract_name(text),
            'email': self._extract_email(text),
            'phone': self._extract_phone(text),
            'skills': self._extract_skills(text),
            'experience_years': self._estimate_experience(text),
            'education': self._extract_education(text),
            'raw_text': text
        }
        
        return profile
    
    def _extract_text(self, filepath: str) -> str:
        """Extract text from PDF or DOCX file"""
        if filepath.endswith('.pdf'):
            return self._extract_from_pdf(filepath)
        elif filepath.endswith('.docx') or filepath.endswith('.doc'):
            return self._extract_from_docx(filepath)
        else:
            raise ValueError("Unsupported file format")
    
    def _extract_from_pdf(self, filepath: str) -> str:
        """Extract text from PDF using pdfplumber"""
        text = ""
        try:
            with pdfplumber.open(filepath) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() or ""
        except:
            # Fallback to PyPDF2
            with open(filepath, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() or ""
        return text
    
    def _extract_from_docx(self, filepath: str) -> str:
        """Extract text from DOCX file"""
        doc = docx.Document(filepath)
        return "\n".join([paragraph.text for paragraph in doc.paragraphs])
    
    def _extract_name(self, text: str) -> str:
        """Extract name from resume (first line heuristic)"""
        lines = text.strip().split('\n')
        for line in lines[:5]:  # Check first 5 lines
            line = line.strip()
            if line and len(line.split()) <= 4 and not '@' in line:
                return line
        return "Unknown"
    
    def _extract_email(self, text: str) -> str:
        """Extract email address"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        match = re.search(email_pattern, text)
        return match.group(0) if match else ""
    
    def _extract_phone(self, text: str) -> str:
        """Extract phone number"""
        phone_pattern = r'(\+\d{1,3}[-.]?)?\(?\d{3}\)?[-.]?\d{3}[-.]?\d{4}'
        match = re.search(phone_pattern, text)
        return match.group(0) if match else ""
    
    def _extract_skills(self, text: str) -> List[str]:
        """Extract skills from resume text"""
        text_lower = text.lower()
        found_skills = []
        
        for category, skills in self.common_skills.items():
            for skill in skills:
                # Check for whole word matches
                pattern = r'\b' + re.escape(skill.lower()) + r'\b'
                if re.search(pattern, text_lower):
                    found_skills.append(skill)
        
        return list(set(found_skills))  # Remove duplicates
    
    def _estimate_experience(self, text: str) -> int:
        """Estimate years of experience from resume"""
        # Look for patterns like "5 years", "5+ years", "2019-2023"
        year_patterns = [
            r'(\d+)\+?\s*years?\s*(of\s*)?experience',
            r'experience:?\s*(\d+)\+?\s*years?',
        ]
        
        for pattern in year_patterns:
            match = re.search(pattern, text.lower())
            if match:
                return int(match.group(1))
        
        # Try to count date ranges
        date_pattern = r'(20\d{2})\s*[-–—]\s*(20\d{2}|present|current)'
        matches = re.findall(date_pattern, text.lower())
        
        if matches:
            total_years = 0
            for start, end in matches:
                start_year = int(start)
                end_year = 2025 if end in ['present', 'current'] else int(end)
                total_years += (end_year - start_year)
            return min(total_years, 30)  # Cap at 30 years
        
        return 0
    
    def _extract_education(self, text: str) -> List[str]:
        """Extract education information"""
        education = []
        degrees = ['bachelor', 'master', 'phd', 'mba', 'b.s.', 'm.s.', 'b.a.', 'm.a.', 
                  'associate', 'diploma', 'certification']
        
        text_lower = text.lower()
        for degree in degrees:
            if degree in text_lower:
                education.append(degree.title())
        
        return list(set(education))
