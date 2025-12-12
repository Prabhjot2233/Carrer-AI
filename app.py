from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import os
from werkzeug.utils import secure_filename
from resume_parser import ResumeParser
from job_matcher import JobMatcher
from job_fetcher import JobFetcher
from config import config
from datetime import datetime

app = Flask(__name__)

# Load configuration
env = os.environ.get('FLASK_ENV', 'development')
app.config.from_object(config[env])

# Create uploads folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/')
def index():
    """Homepage with resume upload form"""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_resume():
    """Handle resume upload and parsing"""
    try:
        if 'resume' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['resume']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if file and allowed_file(file.filename):
            # Generate unique filename
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"{timestamp}_{secure_filename(file.filename)}"
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Parse the resume
            parser = ResumeParser()
            profile = parser.parse(filepath)
            
            # Store in session for later use
            session['profile'] = profile
            session['filename'] = filename
            
            return redirect(url_for('show_results', filename=filename))
        
        return jsonify({'error': 'Invalid file type. Please upload PDF or DOCX'}), 400
    
    except Exception as e:
        app.logger.error(f"Error uploading resume: {str(e)}")
        return jsonify({'error': f'Error processing resume: {str(e)}'}), 500

@app.route('/results/<filename>')
def show_results(filename):
    """Show matched jobs for the parsed resume"""
    try:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        if not os.path.exists(filepath):
            return redirect(url_for('index'))
        
        # Parse resume
        parser = ResumeParser()
        profile = parser.parse(filepath)
        
        # Fetch jobs
        job_fetcher = JobFetcher()
        jobs = job_fetcher.fetch_jobs(
            profile['skills'], 
            location='Remote',
            limit=app.config['JOBS_PER_FETCH']
        )
        
        # Match jobs
        matcher = JobMatcher()
        matched_jobs = matcher.match_jobs(profile, jobs)
        
        # Add insights
        insights = {
            'avg_score': sum(j['match_score'] for j in matched_jobs) / len(matched_jobs) if matched_jobs else 0,
            'excellent_count': len([j for j in matched_jobs if j['match_score'] >= 80]),
            'good_count': len([j for j in matched_jobs if j['match_score'] >= 65]),
        }
        
        return render_template('results.html', 
                             profile=profile, 
                             jobs=matched_jobs,
                             insights=insights)
    
    except Exception as e:
        app.logger.error(f"Error showing results: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/analyze', methods=['POST'])
def analyze_api():
    """API endpoint for resume analysis"""
    try:
        if 'resume' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['resume']
        
        if file and allowed_file(file.filename):
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"{timestamp}_{secure_filename(file.filename)}"
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            parser = ResumeParser()
            profile = parser.parse(filepath)
            
            job_fetcher = JobFetcher()
            jobs = job_fetcher.fetch_jobs(
                profile['skills'], 
                location='Remote',
                limit=app.config['JOBS_PER_FETCH']
            )
            
            matcher = JobMatcher()
            matched_jobs = matcher.match_jobs(profile, jobs)
            
            # Get skill recommendations
            recommendations = matcher.suggest_improvements(profile, matched_jobs[:10])
            
            return jsonify({
                'success': True,
                'profile': {
                    'name': profile['name'],
                    'email': profile['email'],
                    'phone': profile['phone'],
                    'experience_years': profile['experience_years'],
                    'skills': profile['skills'],
                    'education': profile['education']
                },
                'matched_jobs': [{
                    'title': job['title'],
                    'company': job['company'],
                    'location': job['location'],
                    'match_score': job['match_score'],
                    'match_category': job['match_category'],
                    'url': job['url']
                } for job in matched_jobs[:10]],
                'recommendations': recommendations,
                'statistics': {
                    'total_jobs': len(matched_jobs),
                    'excellent_matches': len([j for j in matched_jobs if j['match_score'] >= 80]),
                    'good_matches': len([j for j in matched_jobs if j['match_score'] >= 65]),
                    'avg_score': sum(j['match_score'] for j in matched_jobs) / len(matched_jobs) if matched_jobs else 0
                }
            })
        
        return jsonify({'error': 'Invalid file'}), 400
    
    except Exception as e:
        app.logger.error(f"API error: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.errorhandler(413)
def too_large(e):
    """Handle file too large error"""
    return jsonify({'error': 'File size exceeds 16MB limit'}), 413

@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors"""
    return render_template('index.html'), 404

@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors"""
    app.logger.error(f"Internal error: {str(e)}")
    return jsonify({'error': 'Internal server error'}), 500

# Vercel serverless handler
handler = app

if __name__ == '__main__':
    # Using port 5001 to avoid conflict with macOS AirPlay Receiver (port 5000)
    print("\n" + "="*60)
    print("🚀 CareerMatch AI Server Starting...")
    print("="*60)
    print(f"✅ Server running at: http://127.0.0.1:5001")
    print(f"✅ Or access via: http://localhost:5001")
    print("="*60 + "\n")
    app.run(debug=True, port=5001, host='127.0.0.1')
