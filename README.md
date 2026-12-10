# AI Resume-JD Matcher

> 🚀 **Live Demo:** [Streamlit](https://settings-8krufmqm9wjttpxehvgb4u.streamlit.app/) | [Render](https://resume-job-description-matcher-o7xk.onrender.com/)

A Streamlit web app that analyzes how well a resume fits a job description (JD) using Google Gemini and semantic search. Upload up to 3 resumes, paste a job description, and get actionable analysis across 4 tabs.

---

## What It Does

### Tab 1: Global Analysis
- **Match Score (0-100):** how well your resume fits the JD
- **Missing Keywords:** top 5 terms in the JD not found in your resume
- **Bullet Rewrites:** 3 suggested improvements tailored to the JD
- **Gap Analysis:** short summary of what's missing

### Tab 2: Section Analysis
- Individual scores for Professional Summary, Technical Skills, Experience, Projects, and Education
- Strengths, weaknesses, and one concrete suggestion per section
- Overall verdict

### Tab 3: Compare Resumes
- Upload 2-3 resume versions and compare them against the same JD
- Comparison table: match score, quantification score, and missing keywords
- Per-resume details and a final verdict on which resume to submit

### Tab 4: Generate Documents
- **Cover Letter:** tailored to the JD, downloads as `.txt`
- **Resume Rewrite:** section-by-section bullet rewrites with reasoning and what to add or remove, downloads as `.txt`
- **Full Resume PDF:** complete resume rewritten for the JD, auto-fits to 1 page, downloads as PDF

---

## How It Works

```
┌──────────────┐     ┌──────────────┐     ┌──────────────────┐
│  Streamlit   │ ──> │  pdfplumber  │ ──> │  Resume bullets  │
│      UI      │     │  PDF parser  │     │  (text chunks)   │
└──────────────┘     └──────────────┘     └────────┬─────────┘
                                                   │
                           ┌───────────────────────┴───┐
                           ▼                           ▼
                ┌────────────────────┐        ┌─────────────────┐
                │ sentence-          │        │   JD keyword    │
                │ transformers       │        │   extraction    │
                │ (MiniLM-L6-v2)     │        └────────┬────────┘
                │ embeddings + RAG   │                 │
                └─────────┬──────────┘                 │
                          └─────────────┬──────────────┘
                                        ▼
                          ┌──────────────────────────┐
                          │        Gemini API        │
                          │  (analysis + rewrites)   │
                          └─────────────┬────────────┘
                                        ▼
                          ┌──────────────────────────┐
                          │  Match score · keywords  │
                          │  rewrites · gap analysis │
                          │  section scores · PDF    │
                          └──────────────────────────┘
```

---

## Tech Stack

- **Python 3.11+**
- **[Streamlit](https://streamlit.io):** UI
- **[Google Gemini API](https://aistudio.google.com/docs/api-key):** AI analysis and generation
- **[sentence-transformers](https://www.sbert.net):** semantic retrieval (`all-MiniLM-L6-v2`)
- **[pdfplumber](https://github.com/jsvine/pdfplumber):** PDF parsing
- **[ReportLab](https://www.reportlab.com):** PDF generation
- **[pytest](https://pytest.org):** testing

---

## Setup

Clone the repository (replace `<your-username>` with the repository owner):

```bash
git clone https://github.com/<your-username>/resume-job-description-matcher.git
cd resume-job-description-matcher
```

Create and activate a virtual environment:

```bash
cd resume-matcher
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

Run only the activation command for your operating system, then install the dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```
GEMINI_API_KEY=your-api-key-here
```

Run the app:

```bash
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501).

---

## Run Tests

```bash
pytest tests/ -v
```

---

## Deploy on Streamlit Cloud

1. Push the repo to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io).
3. Connect the repo and set the main file to `app.py`.
4. Add `GEMINI_API_KEY` in the app's **Secrets** settings.

---

## Project Structure

```
resume-job-description-matcher/
├── app.py              # Streamlit UI (4 tabs)
├── matcher.py          # Gemini API logic
├── pdf_parser.py       # PDF text extraction
├── pdf_generator.py    # Resume PDF generation (ReportLab)
├── prompts.py          # Gemini prompts
├── requirements.txt
├── .gitignore
├── README.md
└── tests/
    └── test_matcher.py
```
