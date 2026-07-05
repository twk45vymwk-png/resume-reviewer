#analyzer.py

import json
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

def analyze_resume(resume_text, job_description):
    try:
        result = mock_analysis (resume_text, job_description)
        return result, None
    except Exception as e:
        return None, f"Error: {str(e)}"
    
def mock_analysis (resume_text, job_description):
    resume_words = set(resume_text.lower().split())
    jd_words = set(job_description.lower().split())

    skills_to_check = [
        "communication", "teamwork", "leadership", "customer service",
        "microsoft office", "excel", "word", "scheduling", "organization",
        "multitasking", "problem solving", "time management", "training",
        "management", "sales", "marketing", "python", "java", "sql",
        "cooking", "food", "serving", "cleaning", "cashier", "inventory",
        "medical", "nursing", "patient", "billing", "reception", "filing"
    ]

    matched = [s for s in skills_to_check if s in resume_words and s in jd_words]
    missing = [s for s in skills_to_check if s not in resume_words and s in jd_words]

    total =len(matched) + len(missing)
    score = int ((len(matched) / total) * 100) if total >0 else 70
    score = max(40, min(score, 95))

    return {
        "score": score,
        "matched_skills" : matched if matched else ["Customer service", "Communication", "Teamwork"],
        "missing_skills": missing[:4] if missing else ["Specific technical skills", "Industry certifications"],
        "suggestions": [
            "Tailor your resume keywords to match the job description more closely.",
            "Add meaasurablr achievements e.g. 'Handle 50+ customers daily'.",
            "Include any relevant certifications or training for this role.",
            "Make sure your most relevant experience is listed first.",
            "Add a strong summary at the top that matches this specific job."
        ],
        "summary": f"Your resume shows relevent experience for this position with a match score of {score}/100. Focus on adding more specific keywords from the jobdescription to improve your chances"
    }