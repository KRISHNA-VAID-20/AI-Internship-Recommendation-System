# InternMatch AI 2.0 — Intelligent Internship Recommendation & Skill Adaptation System

An advanced full-stack AI-powered internship discovery, skill gap analysis, counterfactual simulation, and personalized learning adaptation platform built with React, FastAPI, SQLite, and scikit-learn.

---

## 1. Important Data & Academic Disclaimer
The included internship records are illustrative demonstration data. They are not verified or live vacancies from the official PM Internship Scheme portal, nor does the system have a live government portal integration. Compatibility scores represent algorithmic relevance and are not probabilities or guarantees of employer selection.

---

## 2. Core Concept & Closed-Loop Workflow
Traditional recommendation platforms merely match students with jobs based on what they already know. **InternMatch AI 2.0** turns recommendations into an adaptive growth pathway:

$$\text{STUDENT PROFILE} \longrightarrow \text{MATCHING} \longrightarrow \text{SKILL GAP ANALYSIS} \longrightarrow \text{WHAT-IF SIMULATION} \longrightarrow \text{LEARNING ROADMAP} \longrightarrow \text{BETTER OPPORTUNITIES}$$

---

## 3. Key Features

### 1. Intelligent Skill Gap Analyzer (`POST /api/skill-gap`)
- Compares student skills against internship requirements.
- Distinguishes matched skills vs. missing skills with match percentages.
- Prioritizes missing skills into **High**, **Medium**, and **Low Priority** tiers based on title alignment, prerequisite depth, and employer emphasis.

### 2. Skill Equivalency & Normalization Engine (`GET /api/skills`)
- Canonical taxonomy of skills with aliases, abbreviations, and acronyms (e.g., `ML` $\rightarrow$ `Machine Learning`, `JS` $\rightarrow$ `JavaScript`, `Py` $\rightarrow$ `Python`, `Postgres` $\rightarrow$ `PostgreSQL`, `React JS` $\rightarrow$ `React`).
- Distinguishes **equivalent skills** (aliases), **related skills** (e.g., Python $\leftrightarrow$ Pandas), and **prerequisites** (e.g., Python is required for Machine Learning).

### 3. What-If Internship Simulator (`POST /api/simulate`)
- Allows students to ask: *"What if I learn SQL and Pandas? How do my rankings change?"*
- Runs counterfactual evaluations strictly **in-memory** without modifying or polluting the SQLite database.
- Outputs before-and-after comparison tables, score deltas ($+\Delta\%$), newly unlocked opportunities, and attributes which specific hypothetical skill caused each score boost.

### 4. Explainable AI (XAI) Recommendation Attribution
- Deconstructs compatibility scores using a transparent mathematical formula:
  $$\text{Total Score} = 0.45 \times \text{Skills} + 0.35 \times \text{TF-IDF Cosine Sim} + 0.10 \times \text{Location} + 0.10 \times \text{Sector}$$
- Surfaces positive ranking drivers, areas to improve, and factor point contribution breakdowns.

### 5. Personalized Learning Roadmap Generator (`POST /api/roadmap`)
- Generates a structured multi-week curriculum for identified skill gaps.
- Applies topological sorting to guarantee prerequisite skills are learned first (e.g., Python before Pandas or Deep Learning).
- Includes weekly topics, practical hands-on exercises, mini-project capstones, and curated free documentation links.
- Interactive progress checkboxes persist completion state to SQLite (`saved_roadmaps` and `roadmap_progress`).

---

## 4. Technology Stack
- **Frontend:** React 18, Vite, CSS3 Flexbox/Grid, Responsive Dark/Glass UI.
- **Backend:** Python 3.12+, FastAPI, Uvicorn, scikit-learn, Pydantic.
- **Database:** SQLite (`backend/profiles.db`).
- **Algorithm:** TF-IDF Vectorization, Cosine Similarity, Skill Set Intersection with Normalization, Multi-Factor Weighted Scoring.

---

## 5. Quick Start Instructions

### A. Run Backend (FastAPI)
```powershell
cd backend
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```
API Documentation (Swagger UI): [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### B. Run Frontend (React + Vite)
In a second terminal:
```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```
Open [http://localhost:5173](http://localhost:5173) in your browser.

---

## 6. Running the Automated Test Suite
The project includes a 10-scenario automated verification suite validating normalization, gap analysis, what-if database isolation, topological sort, and XAI factor weights:

```powershell
backend\.venv\Scripts\python.exe backend\tests\test_skill_adaptation.py
```

---

## 7. Architecture Overview
```
AI_Internship_System/
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI application & REST endpoints
│   │   ├── skill_normalizer.py     # Canonical taxonomy, aliases, prerequisites
│   │   ├── skill_gap_analyzer.py   # Skill gap detection & priority tiers
│   │   ├── what_if_simulator.py    # In-memory counterfactual simulation
│   │   ├── explanation_engine.py   # Explainable AI (XAI) factor decomposition
│   │   ├── roadmap_generator.py    # Prerequisite-aware learning curriculum
│   │   └── database.py             # SQLite database persistence & migrations
│   ├── tests/
│   │   └── test_skill_adaptation.py# 10-scenario verification suite
│   ├── profiles.db                 # Local SQLite database
│   └── requirements.txt
├── dataset/
│   └── internships.json            # Demonstration internship records
└── frontend/
    ├── src/
    │   ├── App.jsx                 # Main application dashboard & modals
    │   ├── style.css               # Premium responsive stylesheet
    │   └── main.jsx
    └── package.json
```
