import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "dataset" / "internships.json"
DB_FILE = ROOT / "backend" / "profiles.db"

app = FastAPI(
    title="InternMatch AI",
    description="AI-based internship recommendation engine - academic demonstration MVP",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class StudentProfile(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    degree: str = "B.E."
    branch: str = "AIML"
    skills: list[str] = Field(default_factory=list)
    interests: list[str] = Field(default_factory=list)
    preferred_location: str = "Any"
    min_stipend: int = Field(default=0, ge=0)


def init_db():
    DB_FILE.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_FILE) as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS student_profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                profile_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
        con.commit()


@app.on_event("startup")
def startup():
    init_db()


def load_internships():
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open(encoding="utf-8") as f:
        return json.load(f)


def clean_set(items):
    return {x.strip().lower() for x in items if x and x.strip()}


def calculate_text_similarity(student, internship):
    student_text = " ".join(
        [student.branch, student.degree] + student.skills + student.interests
    )
    internship_text = " ".join([
        internship["title"], internship["description"], internship["sector"]
    ] + internship["skills"])
    try:
        vectors = TfidfVectorizer(stop_words="english").fit_transform(
            [student_text, internship_text]
        )
        return float(cosine_similarity(vectors[0:1], vectors[1:2])[0][0])
    except ValueError:
        return 0.0


def rank_one(student, item):
    degree_ok = "Any" in item["eligible_degrees"] or student.degree in item["eligible_degrees"]
    branch_ok = "Any" in item["eligible_branches"] or student.branch in item["eligible_branches"]
    stipend_ok = item["stipend"] >= student.min_stipend

    # Mandatory eligibility checks happen before ranking.
    if not (degree_ok and branch_ok and stipend_ok):
        return None

    student_skills = clean_set(student.skills)
    required_skills = clean_set(item["skills"])
    matched = sorted(student_skills & required_skills)
    skill_score = len(matched) / max(len(required_skills), 1)

    semantic_score = calculate_text_similarity(student, item)

    wanted_location = student.preferred_location.strip().lower()
    actual_location = item["location"].strip().lower()
    location_score = 1.0 if (
        wanted_location in ("", "any")
        or wanted_location in actual_location
        or actual_location == "remote"
    ) else 0.0

    interests = clean_set(student.interests)
    sector = item["sector"].lower()
    interest_score = 1.0 if (
        sector in interests
        or any(word in sector or sector in word for word in interests)
    ) else 0.0

    total = (
        0.45 * skill_score
        + 0.35 * semantic_score
        + 0.10 * location_score
        + 0.10 * interest_score
    )

    reasons = []
    if matched:
        reasons.append("Matched skills: " + ", ".join(matched))
    if location_score:
        reasons.append("Location preference is compatible")
    if interest_score:
        reasons.append("Internship sector matches your interests")
    if not reasons:
        reasons.append("Relevant text similarity with your profile")

    return {
        **item,
        "compatibility_score": round(total * 100, 1),
        "skill_score": round(skill_score * 100, 1),
        "text_similarity_score": round(semantic_score * 100, 1),
        "location_score": round(location_score * 100, 1),
        "interest_score": round(interest_score * 100, 1),
        "matched_skills": matched,
        "explanation": reasons,
    }


@app.get("/")
def home():
    return {
        "message": "InternMatch AI backend is running",
        "docs": "/docs",
        "note": "Internship records are illustrative demo data, not verified live vacancies."
    }


@app.get("/api/health")
def health():
    return {"status": "healthy"}


@app.get("/api/internships")
def internships():
    data = load_internships()
    return {"count": len(data), "internships": data, "data_source": "illustrative_demo_data"}


@app.post("/api/recommend")
def recommend(profile: StudentProfile):
    data = load_internships()
    ranked = []
    eligible_count = 0

    for item in data:
        result = rank_one(profile, item)
        if result is not None:
            eligible_count += 1
            ranked.append(result)

    ranked.sort(key=lambda x: x["compatibility_score"], reverse=True)
    top_matches = ranked[:5]

    with sqlite3.connect(DB_FILE) as con:
        cursor = con.execute(
            "INSERT INTO student_profiles (name, profile_json, created_at) VALUES (?, ?, ?)",
            (
                profile.name,
                profile.model_dump_json(),
                datetime.now(timezone.utc).isoformat(),
            ),
        )
        profile_id = cursor.lastrowid
        con.commit()

    return {
        "profile_id": profile_id,
        "student_name": profile.name,
        "eligible_count": eligible_count,
        "recommendations": top_matches,
        "ranking_method": "45% skills + 35% TF-IDF text similarity + 10% location + 10% interests",
        "disclaimer": "Demo records only. Compatibility is not a probability of selection."
    }


@app.get("/api/profiles/{profile_id}")
def get_profile(profile_id: int):
    with sqlite3.connect(DB_FILE) as con:
        row = con.execute(
            "SELECT id, name, profile_json, created_at FROM student_profiles WHERE id = ?",
            (profile_id,),
        ).fetchone()

    if row is None:
        raise HTTPException(status_code=404, detail="Profile not found")

    return {
        "id": row[0],
        "name": row[1],
        "profile": json.loads(row[2]),
        "created_at": row[3],
    }
