# Placement Skill-Gap Analyzer

A Data Science + Computing project for students preparing for campus placements.

Paste a resume and a job description. The tool:
1. Extracts known technical skills from both texts
2. Calculates a transparent skill-match percentage
3. Lists matched skills and missing skills
4. Ranks missing skills so the student knows what to learn first
5. Uses TF-IDF cosine similarity as a second, text-level match score

## Why this project?
Most student projects only predict a label. This one solves a real placement problem, combines NLP, data processing and a web interface, and every score can be explained in an interview.

## Tech stack
Python, Pandas, Scikit-learn (TF-IDF), Streamlit

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

## How the score works
Skill match % = matched required skills / total required skills in the job description × 100.
TF-IDF cosine similarity compares the full resume text with the full job-description text.

## Roadmap
- [ ] Upload resume PDF instead of pasting text
- [ ] Add a larger skill dictionary (cloud, DSA, core CS)
- [ ] Learning roadmap links for each missing skill
- [ ] Save analysis history and show progress over time
