# Placement Skill-Gap Analyzer — Learn It in Easy Words

Kriti, ye project tumhari padhai se bana hai: **Computation + Data Science**.
Resume mein daalne se pehle isko samajhna hai, taaki interview mein har line bol sako.

## Project ek line mein
Student apna **resume** aur company ki **job description (JD)** daalta hai.
Tool batata hai: **kitna match hai, kaunsi skills hain, aur kaunsi seekhni hain.**

## Kaise kaam karta hai — 4 steps
1. **Skill dhundho** — `SKILLS` dictionary mein 20 skills hain (Python, SQL, Pandas...).
   `extract_skills()` dono texts mein ye skills dhundhta hai.
2. **Match nikalo** — jo skills resume aur JD dono mein hain = matched.
   Jo JD mein hain par resume mein nahi = missing.
3. **Score banao** — Skill match % = matched ÷ JD ki total skills × 100.
4. **TF-IDF score** — dusra score poore text ko compare karta hai.
   TF-IDF important words ko zyada weight deta hai, phir cosine similarity
   batati hai dono texts kitne milte-julte hain (0 = bilkul nahi, 1 = same).

## Sample demo (maine test kiya)
Tumhare resume ki skills ko ek **sample** Data Analyst JD se compare kiya:
- **Skill match: 73%** (11 mein se 8 skills matched)
- Matched: Python, SQL, Pandas, Statistics, Machine Learning,
  Data Visualisation, Excel, Git & GitHub
- Missing: **Cloud, Data Structures & Algorithms, NLP**

Dhyaan do — missing mein **DSA** hai, aur wahi tum Litcoder mein seekh rahi ho.
Matlab ye project khud tumhe batata hai pehle kya seekhna hai.

## Interview mein kya bolna hai
- "Maine dictionary-based skill extraction use kiya, taaki score explain kar sakun."
- "TF-IDF cosine similarity dusra, text-level score deta hai."
- "Limitation: abhi 20 skills ki dictionary hai aur resume paste karna padta hai.
  Next step PDF upload aur badi dictionary hai."

## Chalana kaise hai
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Order yaad rakho
Pehle samjho → phir GitHub par daalo → phir resume mein.
Bina samjhe resume mein daalna placement mein ulta padega.
