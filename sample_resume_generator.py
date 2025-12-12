"""
Sample Resume Generator for Testing
Creates realistic sample resumes in PDF format
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
import os

class SampleResumeGenerator:
    """Generate sample resumes for testing"""
    
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._add_custom_styles()
    
    def _add_custom_styles(self):
        """Add custom styles for resume"""
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=12,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))
        
        self.styles.add(ParagraphStyle(
            name='SectionHeading',
            parent=self.styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#667eea'),
            spaceAfter=6,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        ))
    
    def generate_software_engineer_resume(self, filename='sample_resume_software_engineer.pdf'):
        """Generate a sample software engineer resume"""
        filepath = os.path.join('uploads', filename)
        doc = SimpleDocTemplate(filepath, pagesize=letter,
                              rightMargin=72, leftMargin=72,
                              topMargin=72, bottomMargin=18)
        
        story = []
        
        # Name
        story.append(Paragraph("John Developer", self.styles['CustomTitle']))
        story.append(Paragraph(
            "john.developer@email.com | (555) 123-4567 | San Francisco, CA",
            self.styles['Normal']
        ))
        story.append(Spacer(1, 0.2*inch))
        
        # Summary
        story.append(Paragraph("PROFESSIONAL SUMMARY", self.styles['SectionHeading']))
        story.append(Paragraph(
            "Full Stack Software Engineer with 5 years of experience building scalable web applications "
            "using Python, JavaScript, and cloud technologies. Passionate about clean code and solving "
            "complex problems with elegant solutions.",
            self.styles['Normal']
        ))
        story.append(Spacer(1, 0.1*inch))
        
        # Skills
        story.append(Paragraph("TECHNICAL SKILLS", self.styles['SectionHeading']))
        skills_text = """
        <b>Languages:</b> Python, JavaScript, TypeScript, Java, SQL<br/>
        <b>Web:</b> React, Node.js, Express, Django, Flask, HTML, CSS<br/>
        <b>Database:</b> PostgreSQL, MongoDB, Redis, MySQL<br/>
        <b>Cloud:</b> AWS, Docker, Kubernetes, CI/CD, Jenkins<br/>
        <b>Tools:</b> Git, Jira, Agile, REST API, GraphQL
        """
        story.append(Paragraph(skills_text, self.styles['Normal']))
        story.append(Spacer(1, 0.1*inch))
        
        # Experience
        story.append(Paragraph("WORK EXPERIENCE", self.styles['SectionHeading']))
        
        story.append(Paragraph("<b>Senior Software Engineer</b> - TechCorp Inc.", self.styles['Normal']))
        story.append(Paragraph("2021 - Present | San Francisco, CA", self.styles['Normal']))
        experience1 = """
        • Led development of microservices architecture serving 1M+ users<br/>
        • Improved application performance by 40% through code optimization<br/>
        • Mentored junior developers and conducted code reviews<br/>
        • Technologies: Python, Django, React, AWS, Docker
        """
        story.append(Paragraph(experience1, self.styles['Normal']))
        story.append(Spacer(1, 0.1*inch))
        
        story.append(Paragraph("<b>Software Engineer</b> - StartupX", self.styles['Normal']))
        story.append(Paragraph("2019 - 2021 | San Francisco, CA", self.styles['Normal']))
        experience2 = """
        • Built RESTful APIs handling 10K+ requests per minute<br/>
        • Implemented CI/CD pipelines reducing deployment time by 60%<br/>
        • Collaborated with cross-functional teams in Agile environment<br/>
        • Technologies: Node.js, Express, MongoDB, React
        """
        story.append(Paragraph(experience2, self.styles['Normal']))
        story.append(Spacer(1, 0.1*inch))
        
        # Education
        story.append(Paragraph("EDUCATION", self.styles['SectionHeading']))
        story.append(Paragraph(
            "<b>Bachelor of Science in Computer Science</b><br/>"
            "University of California, Berkeley | 2015 - 2019",
            self.styles['Normal']
        ))
        
        doc.build(story)
        return filepath
    
    def generate_data_scientist_resume(self, filename='sample_resume_data_scientist.pdf'):
        """Generate a sample data scientist resume"""
        filepath = os.path.join('uploads', filename)
        doc = SimpleDocTemplate(filepath, pagesize=letter,
                              rightMargin=72, leftMargin=72,
                              topMargin=72, bottomMargin=18)
        
        story = []
        
        # Name
        story.append(Paragraph("Sarah Analytics", self.styles['CustomTitle']))
        story.append(Paragraph(
            "sarah.analytics@email.com | (555) 987-6543 | Boston, MA",
            self.styles['Normal']
        ))
        story.append(Spacer(1, 0.2*inch))
        
        # Summary
        story.append(Paragraph("PROFESSIONAL SUMMARY", self.styles['SectionHeading']))
        story.append(Paragraph(
            "Data Scientist with 4 years of experience in machine learning, statistical analysis, "
            "and data visualization. Skilled in Python, R, and SQL with a track record of delivering "
            "data-driven insights that drive business decisions.",
            self.styles['Normal']
        ))
        story.append(Spacer(1, 0.1*inch))
        
        # Skills
        story.append(Paragraph("TECHNICAL SKILLS", self.styles['SectionHeading']))
        skills_text = """
        <b>Programming:</b> Python, R, SQL, Java<br/>
        <b>ML/AI:</b> TensorFlow, PyTorch, Scikit-learn, Keras<br/>
        <b>Data:</b> Pandas, NumPy, Matplotlib, Seaborn, Tableau<br/>
        <b>Database:</b> PostgreSQL, MySQL, MongoDB<br/>
        <b>Tools:</b> Jupyter, Git, Docker, AWS
        """
        story.append(Paragraph(skills_text, self.styles['Normal']))
        story.append(Spacer(1, 0.1*inch))
        
        # Experience
        story.append(Paragraph("WORK EXPERIENCE", self.styles['SectionHeading']))
        
        story.append(Paragraph("<b>Senior Data Scientist</b> - DataCorp", self.styles['Normal']))
        story.append(Paragraph("2022 - Present | Boston, MA", self.styles['Normal']))
        experience1 = """
        • Developed ML models achieving 92% accuracy for customer churn prediction<br/>
        • Led A/B testing initiatives resulting in 25% increase in user engagement<br/>
        • Created interactive dashboards in Tableau for C-level executives<br/>
        • Technologies: Python, TensorFlow, Scikit-learn, Tableau, AWS
        """
        story.append(Paragraph(experience1, self.styles['Normal']))
        story.append(Spacer(1, 0.1*inch))
        
        story.append(Paragraph("<b>Data Scientist</b> - Analytics Plus", self.styles['Normal']))
        story.append(Paragraph("2020 - 2022 | Boston, MA", self.styles['Normal']))
        experience2 = """
        • Built predictive models for sales forecasting with 85% accuracy<br/>
        • Performed statistical analysis on large datasets (10M+ records)<br/>
        • Automated data pipelines reducing processing time by 50%<br/>
        • Technologies: Python, Pandas, SQL, R
        """
        story.append(Paragraph(experience2, self.styles['Normal']))
        story.append(Spacer(1, 0.1*inch))
        
        # Education
        story.append(Paragraph("EDUCATION", self.styles['SectionHeading']))
        story.append(Paragraph(
            "<b>Master of Science in Data Science</b><br/>"
            "MIT | 2018 - 2020<br/><br/>"
            "<b>Bachelor of Science in Statistics</b><br/>"
            "Boston University | 2014 - 2018",
            self.styles['Normal']
        ))
        
        doc.build(story)
        return filepath


if __name__ == '__main__':
    # Create uploads directory if it doesn't exist
    os.makedirs('uploads', exist_ok=True)
    
    generator = SampleResumeGenerator()
    
    print("Generating sample resumes...")
    resume1 = generator.generate_software_engineer_resume()
    print(f"✅ Created: {resume1}")
    
    resume2 = generator.generate_data_scientist_resume()
    print(f"✅ Created: {resume2}")
    
    print("\nSample resumes created successfully!")
    print("You can now test the application with these resumes.")
