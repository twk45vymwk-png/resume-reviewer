#app.py

import streamlit as st #import the Streamlit library and named it 'st'
from utils import extract_text_from_pdf #import extract_text_from_pdf func from utils.py
from analyzer import analyze_resume #import analyze_resume from analyzer.py

# st.set_page_config(page_title="Resume Reviewer", page_icon="📄") #set_page_config is the fixed code from Streamlit

st.title("📄 AI Resume Reviewer")
st.write("Upload your resume and paste the job description to get a match score and suggestions.")

# --- Inputs ---
uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])
job_description = st.text_area("Paste the job description here", height=200)

# --- Analyze Button ---
if st.button("Analyze Resume"):
    if not uploaded_file:
        st.warning("Please upload a resume PDF")
    elif not job_description.strip():
        st.warning("Please paste a job description")
    else:
        with st.spinner("Analyzing your resume..."):
            resume_text, error = extract_text_from_pdf(uploaded_file)

            if error:
                st.error(error)
            else:
                result, error = analyze_resume(resume_text, job_description)

                if error:
                    st.error(error)
                else:
                    # --- Results ---
                    st.success("Analysis complete!")

                    st.metric("Match Score", f"{result['score']}/100")

                    st.subheader("📝 Summary")
                    st.write(result['summary'])

                    col1, col2 = st.columns(2)

                    with col1:
                        st.subheader("✅ Matched Skills")
                        for skill in result['matched_skills']:
                            st.write(f"• {skill}")

                    with col2:
                        st.subheader("❌ Missing Skills")
                        for skill in result['missing_skills']:
                            st.write(f"• {skill}")

                    st.subheader("💡 Suggestions")
                    for i, tip in enumerate(result['suggestions'], 1):
                        st.write(f"{i}. {tip}")