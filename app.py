"""Placement Skill-Gap Analyzer.

Paste a resume and a job description, get a skill-match score,
matched skills, missing skills, and a TF-IDF text similarity score.
"""

import re

import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Skill dictionary: skill name -> words/phrases that indicate it.
SKILLS = {
    "Python": ["python"],
    "SQL": ["sql", "mysql", "postgresql"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "Machine Learning": ["machine learning", "ml model"],
    "Deep Learning": ["deep learning", "neural network"],
    "Data Visualisation": ["matplotlib", "seaborn", "tableau", "power bi"],
    "Statistics": ["statistics", "hypothesis testing", "a/b testing"],
    "Excel": ["excel"],
    "Git & GitHub": ["git", "github"],
    "Flask": ["flask"],
    "Docker": ["docker"],
    "Cloud": ["aws", "azure", "gcp", "cloud"],
    "Big Data": ["spark", "hadoop", "big data"],
    "NLP": ["nlp", "natural language"],
    "DBMS": ["dbms", "database management"],
    "Data Structures & Algorithms": ["data structures", "algorithms", "dsa"],
    "C++": ["c++"],
    "Java": ["java"],
}


def extract_skills(text: str) -> set:
    """Return the set of known skills mentioned in the text."""
    text = text.lower()
    found = set()
    for skill, keywords in SKILLS.items():
        for keyword in keywords:
            # Lookarounds (not \b) so skills like "c++" also match,
            # while "java" still does not match inside "javascript".
            if re.search(r"(?<![a-z0-9])" + re.escape(keyword) + r"(?![a-z0-9])", text):
                found.add(skill)
                break
    return found


def tfidf_similarity(resume: str, jd: str) -> float:
    """Cosine similarity between resume and job description (0 to 1)."""
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform([resume, jd])
    return float(cosine_similarity(matrix[0], matrix[1])[0][0])


st.title("Placement Skill-Gap Analyzer")
st.write("Paste your resume and a job description to see your skill match.")

resume_text = st.text_area("Your resume text", height=220)
jd_text = st.text_area("Job description", height=220)

if st.button("Analyze"):
    if not resume_text.strip() or not jd_text.strip():
        st.warning("Please paste both the resume and the job description.")
    else:
        resume_skills = extract_skills(resume_text)
        jd_skills = extract_skills(jd_text)
        matched = resume_skills & jd_skills
        missing = jd_skills - resume_skills

        if jd_skills:
            match_pct = len(matched) / len(jd_skills) * 100
        else:
            match_pct = 0.0

        st.metric("Skill match", f"{match_pct:.0f}%")
        st.metric("Text similarity (TF-IDF)", f"{tfidf_similarity(resume_text, jd_text) * 100:.0f}%")
        st.subheader("Matched skills")
        st.write(", ".join(sorted(matched)) or "None found")
        st.subheader("Missing skills - learn these first")
        st.write(", ".join(sorted(missing)) or "No missing skills. Great match!")
