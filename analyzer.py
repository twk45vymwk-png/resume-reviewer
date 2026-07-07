#analyzer.py

def analyze_resume(resume_text, job_description):  #create a function that received:
                                                   #resume_text = the tect extracted from the resume
                                                   #job_description = the job posting
    try:
        result = mock_analysis (resume_text, job_description) #call another func names mock_analysis to analyze the resume, the returned result is stored in result
        return result, None #analysis succeeded, return result = analysis; None = no error
    except Exception as e:
        return None, f"Error: {str(e)}" #return None = no result; then Error message
    
def mock_analysis (resume_text, job_description): #func named mock_analysis
    resume_words = set(resume_text.lower().split()) #convert the resume into a set of lowercase words, the way using set() helps remove duplicates
    jd_words = set(job_description.lower().split()) #do the same for the job description

    skills_to_check = [ #list of skills your program checks for
        "microsoft office", "excel", "word", "scheduling", "organization",
        "multitasking", "problem solving", "time management", "training",
        "management", "sales", "marketing", "python", "java", "sql",
        "cooking", "food", "serving", "cleaning", "cashier", "inventory",
        "medical", "nursing", "patient", "billing", "reception", "filing"
    ]

    matched = [s for s in skills_to_check if s in resume_words and s in jd_words] #find skills that appear in both the resume and job description
    missing = [s for s in skills_to_check if s not in resume_words and s in jd_words] #find skills that are in the job description but NOT in the resume

    total =len(matched) + len(missing) #count the total number of relevant skills found in the job description
    score = int ((len(matched) / total) * 100) if total >0 else 70 #calculate the resume match score
    score = max(40, min(score, 95)) #keep the score between 40 and 95

    return { #Return a dictionary containing:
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
#this dictionary is stores in result back in: result = mock_analysis(...)
    }