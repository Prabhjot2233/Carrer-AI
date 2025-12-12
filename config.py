"""Configuration settings for the Resume Job Matcher application"""
import os
from datetime import timedelta

class Config:
    """Base configuration"""
    
    # Flask
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = True
    
    # File Upload
    UPLOAD_FOLDER = 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_EXTENSIONS = {'pdf', 'docx', 'doc'}
    
    # Session
    PERMANENT_SESSION_LIFETIME = timedelta(hours=2)
    
    # Job Fetching
    JOBS_PER_FETCH = 50
    CACHE_TIMEOUT = 300  # 5 minutes
    
    # Matching Algorithm Weights
    SKILLS_WEIGHT = 0.50
    EXPERIENCE_WEIGHT = 0.30
    EDUCATION_WEIGHT = 0.10
    TEXT_SIMILARITY_WEIGHT = 0.10
    
    # Match Categories
    MATCH_CATEGORIES = {
        'excellent': 80,
        'great': 65,
        'good': 50,
        'fair': 35,
        'low': 0
    }
    
    # API Keys (set in environment variables)
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
    LINKEDIN_API_KEY = os.environ.get('LINKEDIN_API_KEY')
    INDEED_API_KEY = os.environ.get('INDEED_API_KEY')
    
    # Database (for future use)
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///job_matcher.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    # Override with secure secret key
    SECRET_KEY = os.environ.get('SECRET_KEY')


class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True
    UPLOAD_FOLDER = 'test_uploads'


# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
