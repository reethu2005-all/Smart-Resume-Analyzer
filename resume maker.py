import streamlit as st
import PyPDF2
import re
from collections import Counter

# ------------------ FUNCTIONS ------------------

def extract_text_from_pdf(pdf_file):
    text = ""
    reader = PyPDF2.PdfReader(pdf_file)
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text.lower()

def calculate_match(resume_text, job_text):
    resume_words = re.findall(r'\w+', resume_text)
    job_words = re.findall(r'\w+', job_text)

    common_words = Counter(resume_words) & Counter(job_words)
    match_score = sum(common_words.values())

    total_words = len(set(job_words))
    if total_words == 0:
        return 0

    return round((match_score / total_words) * 100, 2)

# ------------------ UI ------------------

st.set_page_config(page_title="Smart Resume Analyzer", layout="centered")

st.title("📄 Smart Resume Analyzer")
st.write("Upload your resume and paste the job description to check matching score.")

uploaded_resume = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_description = st.text_area("Paste Job Description Here")

if st.button("Analyze Resume"):
    if uploaded_resume and job_description:
        resume_text = extract_text_from_pdf(uploaded_resume)
        match_percentage = calculate_match(resume_text, job_description)

        st.success(f"🎯 Resume Match Score: {match_percentage}%")

        if match_percentage > 70:
            st.balloons()
            st.write("✅ Excellent match!")
        elif match_percentage > 40:
            st.write("⚠️ Moderate match – improve keywords.")
        else:
            st.write("❌ Low match – resume needs optimization.")
    else:
        st.error("Please upload a resume and enter job description.")
