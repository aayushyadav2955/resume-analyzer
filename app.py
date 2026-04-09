"""
AI vs Normal Resume Analyzer
A simple Flask app demonstrating rule-based vs AI-style text analysis
"""

from flask import Flask, render_template, request
import random

# Initialize Flask app
app = Flask(__name__)


# ============================================
# NORMAL ANALYZER (Rule-Based Logic)
# ============================================

def normal_analyze(resume_text):
    """
    Analyzes resume using simple keyword matching.
    No AI involved - just checking if words exist in the text.
    """
    
    # Convert resume to lowercase for case-insensitive matching
    resume_lower = resume_text.lower()
    
    # Predefined list of skills to look for
    skills_to_check = [
        'python', 'java', 'sql', 'javascript', 'html', 'css',
        'communication', 'teamwork', 'leadership', 'problem solving',
        'excel', 'data analysis', 'project management', 'git'
    ]
    
    # Find which skills are present and which are missing
    found_skills = []
    missing_skills = []
    
    for skill in skills_to_check:
        if skill in resume_lower:
            found_skills.append(skill.title())  # Capitalize for display
        else:
            missing_skills.append(skill.title())
    
    # Calculate a simple score
    score = len(found_skills) / len(skills_to_check) * 100
    
    return {
        'found': found_skills,
        'missing': missing_skills,
        'score': round(score, 1)
    }


# ============================================
# AI ANALYZER (Simulated Smart Analysis)
# ============================================

def ai_analyze(resume_text):
    """
    Simulates AI-style analysis with contextual feedback.
    This is NOT real AI - it's pattern matching with smart responses.
    In a real app, this would call an AI API like OpenAI.
    """
    
    resume_lower = resume_text.lower()
    word_count = len(resume_text.split())
    
    # Initialize feedback lists
    strengths = []
    weaknesses = []
    suggestions = []
    
    # --- Analyze Technical Skills ---
    tech_skills = ['python', 'java', 'javascript', 'sql', 'react', 'node']
    found_tech = [s for s in tech_skills if s in resume_lower]
    
    if len(found_tech) >= 3:
        strengths.append(f"Strong technical foundation with {len(found_tech)} programming skills")
    elif len(found_tech) >= 1:
        strengths.append(f"Has technical skills: {', '.join(found_tech).title()}")
    else:
        weaknesses.append("No technical/programming skills mentioned")
        suggestions.append("Consider adding relevant technical skills for your target role")
    
    # --- Analyze Soft Skills ---
    soft_skills = ['communication', 'teamwork', 'leadership', 'problem solving', 'organized']
    found_soft = [s for s in soft_skills if s in resume_lower]
    
    if len(found_soft) >= 2:
        strengths.append("Good emphasis on soft skills and interpersonal abilities")
    else:
        weaknesses.append("Limited soft skills mentioned")
        suggestions.append("Add soft skills like communication, teamwork, or leadership")
    
    # --- Analyze Experience Indicators ---
    experience_words = ['managed', 'led', 'developed', 'created', 'improved', 'achieved']
    found_experience = [w for w in experience_words if w in resume_lower]
    
    if len(found_experience) >= 2:
        strengths.append("Uses strong action verbs to describe achievements")
    else:
        suggestions.append("Use action verbs like 'managed', 'developed', 'achieved' to strengthen impact")
    
    # --- Analyze Length ---
    if word_count < 50:
        weaknesses.append("Resume appears too short")
        suggestions.append("Add more details about your experience and skills")
    elif word_count > 500:
        weaknesses.append("Resume might be too lengthy")
        suggestions.append("Consider condensing to highlight only the most relevant information")
    else:
        strengths.append("Good resume length - detailed but not overwhelming")
    
    # --- Analyze Contact/Professional Info ---
    if '@' in resume_text or 'email' in resume_lower:
        strengths.append("Contact information is included")
    else:
        suggestions.append("Make sure to include your email and contact information")
    
    if 'linkedin' in resume_lower or 'github' in resume_lower:
        strengths.append("Professional online presence mentioned")
    else:
        suggestions.append("Consider adding LinkedIn or GitHub profile links")
    
    # --- Generate Overall Rating ---
    # Simple scoring based on findings
    score = 50  # Base score
    score += len(strengths) * 10
    score -= len(weaknesses) * 8
    score = max(20, min(95, score))  # Keep between 20-95
    
    # Generate a summary message
    if score >= 80:
        summary = "Excellent resume! Well-structured with strong qualifications."
    elif score >= 60:
        summary = "Good resume with room for improvement. Focus on the suggestions below."
    else:
        summary = "Resume needs work. Consider the suggestions to make it more competitive."
    
    return {
        'strengths': strengths if strengths else ["Resume submitted for review"],
        'weaknesses': weaknesses if weaknesses else ["No major issues found"],
        'suggestions': suggestions if suggestions else ["Keep your resume updated regularly"],
        'score': score,
        'summary': summary
    }


# ============================================
# FLASK ROUTES
# ============================================

@app.route('/')
def home():
    """Renders the main page"""
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Handles form submission and performs analysis.
    Returns results to the template.
    """
    
    # Get data from the form
    resume_text = request.form.get('resume', '')
    analysis_type = request.form.get('analysis_type', 'normal')
    
    # Check if resume is empty
    if not resume_text.strip():
        return render_template('index.html', 
                             error="Please paste your resume text first!")
    
    # Perform the appropriate analysis
    if analysis_type == 'normal':
        normal_result = normal_analyze(resume_text)
        return render_template('index.html',
                             resume_text=resume_text,
                             normal_result=normal_result,
                             show_normal=True)
    else:
        ai_result = ai_analyze(resume_text)
        return render_template('index.html',
                             resume_text=resume_text,
                             ai_result=ai_result,
                             show_ai=True)


# ============================================
# RUN THE APP
# ============================================

if __name__ == '__main__':
    # Debug mode for development - shows errors in browser
    app.run(debug=True, port=5000)