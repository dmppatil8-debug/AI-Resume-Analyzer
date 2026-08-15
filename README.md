# 🤖 AI Resume Analyzer

An AI-powered resume analyzer built with Python, Streamlit, PyMuPDF, and the Gemini API.

## 📌 What It Does

The application allows a user to:

1. Upload a resume PDF.
2. Enter a job description.
3. Extract text from the resume using PyMuPDF.
4. Send the resume text and job description to Gemini.
5. Analyze how well the resume matches the job.
6. Display:
   - Match Score
   - Skills Found
   - Missing Skills
   - Strengths
   - Suggestions
   - Summary

## 🏗️ Architecture

Resume PDF  
↓  
PyMuPDF  
↓  
Extracted Resume Text  
↓  
Python Prompt + Job Description  
↓  
Gemini API  
↓  
AI Analysis  
↓  
Streamlit UI

## 🛠️ Technologies Used

- Python
- Streamlit
- PyMuPDF
- Gemini API
- Generative AI
- Natural Language Processing (NLP)

## 📂 Project Structure

```text
AI Resume Analyzer/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore