import os
import json
import streamlit as st
import fitz
from google import genai

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

st.title("AI Resume Analyzer")

job = st.text_area("Job Description")
resume = st.file_uploader("Upload Resume", type="pdf")

if st.button("Analyze Resume"):

    if resume and job:

        pdf = fitz.open(stream=resume.read(), filetype="pdf")
        text = ""

        for page in pdf:
            text += page.get_text()

        prompt = f"""
Compare this resume with the job description.

Return JSON with:
match_score, skills_found, missing_skills, strengths, suggestions.

Resume:
{text}

Job Description:
{job}
"""

        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )

        result = json.loads(
            response.text.replace("```json", "").replace("```", "")
        )

        st.subheader("Match Score")
        st.write(str(result["match_score"]) + "%")

        st.subheader("Skills Found")
        st.write(", ".join(result["skills_found"]))

        st.subheader("Missing Skills")
        st.write(", ".join(result["missing_skills"]))

        st.subheader("Strengths")
        st.write("\n".join(result["strengths"]))

        st.subheader("Suggestions")
        st.write("\n".join(result["suggestions"]))

    else:
        st.warning("Please upload a resume and enter a job description.")
    
    #python -m streamlit run app.py
#     We are looking for a Python Developer / AI Intern.

# Requirements:
# - Basic knowledge of Python
# - Knowledge of Pandas and NumPy
# - Understanding of Machine Learning
# - Knowledge of SQL
# - Basic understanding of REST APIs
# - Familiarity with Git and GitHub
# - Good problem-solving skills

# Responsibilities:
# - Develop Python applications
# - Work with data using Pandas and NumPy
# - Build basic machine learning models
# - Write SQL queries
# - Work with APIs
# - Collaborate with the development team