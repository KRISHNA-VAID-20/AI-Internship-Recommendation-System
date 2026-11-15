# InternMatch AI — Internship Recommendation Engine

A full-stack academic demonstration MVP using React, FastAPI, SQLite and scikit-learn.

## Important data disclaimer
The included internship records are illustrative sample data created for demonstration. They are not verified or live PM Internship Scheme vacancies. Do not present them as official opportunities.

## Features
- Student profile form
- Internship dataset
- Degree, branch and minimum-stipend eligibility filtering
- TF-IDF text similarity with cosine similarity
- Hybrid weighted ranking and explanation
- SQLite storage of submitted profiles
- FastAPI Swagger docs at `/docs`

## Run backend (PowerShell)
```powershell
cd backend
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

## Run frontend (open a second terminal)
```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```
Open http://localhost:5173.

## Ranking design (initial demo weights)
- Skills overlap: 45%
- TF-IDF text similarity: 35%
- Location compatibility: 10%
- Interest/sector match: 10%

These are initial hand-set weights, not learned or optimised weights. Compatibility scores are not probabilities of selection.
