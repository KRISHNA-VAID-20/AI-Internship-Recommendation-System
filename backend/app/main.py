import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

try:
    from app.skill_normalizer import (
        normalize_skill,
        normalize_skills,
        get_all_standard_skills
    )
    from app.skill_gap_analyzer import analyze_skill_gap
    from app.explanation_engine import generate_recommendation_explanation
    from app.what_if_simulator import simulate_skill_acquisition
    from app.roadmap_generator import generate_learning_roadmap
    from app.database import init_db, get_db_connection, DB_FILE, get_sync_status
    from app.model_engine import model_engine
    from app.live_feed_service import live_feed_service
except ImportError:
    from backend.app.skill_normalizer import (
        normalize_skill,
        normalize_skills,
        get_all_standard_skills
    )
    from backend.app.skill_gap_analyzer import analyze_skill_gap
    from backend.app.explanation_engine import generate_recommendation_explanation
    from backend.app.what_if_simulator import simulate_skill_acquisition
    from backend.app.roadmap_generator import generate_learning_roadmap
    from backend.app.database import init_db, get_db_connection, DB_FILE, get_sync_status
    from backend.app.model_engine import model_engine
    from backend.app.live_feed_service import live_feed_service

ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "dataset" / "internships.json"

app = FastAPI(
    title="InternMatch AI - Skill Adaptation Platform",
    description="Intelligent internship recommendation, skill gap analysis, counterfactual what-if simulation and learning roadmap platform",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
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


class SkillGapRequest(BaseModel):
    student_skills: list[str] = Field(default_factory=list)
    internship_id: int


class SimulationRequest(BaseModel):
    profile: StudentProfile
    hypothetical_skills: list[str] = Field(default_factory=list)


class RoadmapRequest(BaseModel):
    missing_skills: list[str] = Field(default_factory=list)
    target_role: Optional[str] = "Target Internship Role"
    weekly_hours: int = Field(default=10, ge=1, le=40)
    student_name: Optional[str] = None


class ProgressRequest(BaseModel):
    roadmap_id: int
    week_number: int
    completed: bool


class ApplicationRequest(BaseModel):
    student_name: str
    internship_id: int


@app.on_event("startup")
def startup():
    init_db()
    live_feed_service.start_background_scheduler(interval_seconds=1800)
    model_engine.load_or_train()


def load_internships() -> List[Dict[str, Any]]:
    return live_feed_service.get_combined_internships()


def calculate_text_similarity(student: StudentProfile, internship: Dict[str, Any]) -> float:
    # Use trained corpus-wide TF-IDF model engine for genuine Inverse Document Frequency weights
    item_id = internship.get("id")
    if item_id is not None:
        sim = model_engine.get_text_similarity(student, item_id)
        if sim > 0:
            return sim

    student_text = " ".join(
        [student.branch, student.degree] + student.skills + student.interests
    )
    internship_text = " ".join([
        internship.get("title", ""),
        internship.get("description", ""),
        internship.get("sector", "")
    ] + internship.get("skills", []))
    try:
        vectors = TfidfVectorizer(stop_words="english").fit_transform(
            [student_text, internship_text]
        )
        return float(cosine_similarity(vectors[0:1], vectors[1:2])[0][0])
    except ValueError:
        return 0.0


def rank_one(student: StudentProfile, item: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    # 1. Eligibility filtering (mandatory gate)
    degree_ok = "Any" in item.get("eligible_degrees", []) or student.degree in item.get("eligible_degrees", [])
    branch_ok = "Any" in item.get("eligible_branches", []) or student.branch in item.get("eligible_branches", [])
    stipend_ok = item.get("stipend", 0) >= student.min_stipend

    if not (degree_ok and branch_ok and stipend_ok):
        return None

    # 2. Skill matching with normalization & equivalency awareness
    student_skills_set = set(normalize_skills(student.skills))
    required_skills_norm = normalize_skills(item.get("skills", []))
    required_skills_set = set(required_skills_norm)

    matched = sorted(list(student_skills_set & required_skills_set))
    missing = sorted(list(required_skills_set - student_skills_set))
    skill_score = len(matched) / max(len(required_skills_set), 1)

    # 3. TF-IDF text similarity
    semantic_score = calculate_text_similarity(student, item)

    # 4. Location score
    wanted_location = student.preferred_location.strip().lower()
    actual_location = item.get("location", "").strip().lower()
    location_score = 1.0 if (
        wanted_location in ("", "any")
        or wanted_location in actual_location
        or actual_location == "remote"
    ) else 0.0

    # 5. Sector / interest score
    interests = {x.strip().lower() for x in student.interests if x and x.strip()}
    sector = item.get("sector", "").lower()
    interest_score = 1.0 if (
        sector in interests
        or any(word in sector or sector in word for word in interests)
    ) else 0.0

    # Hybrid total score
    total = (
        0.45 * skill_score
        + 0.35 * semantic_score
        + 0.10 * location_score
        + 0.10 * interest_score
    )
    total_percent = round(total * 100, 1)

    # Legacy simple explanation list for full backward compatibility
    reasons = []
    if matched:
        reasons.append("Matched skills: " + ", ".join(matched))
    if location_score:
        reasons.append("Location preference is compatible")
    if interest_score:
        reasons.append("Internship sector matches your interests")
    if not reasons:
        reasons.append("Relevant text similarity with your profile")

    # Granular Explainable AI (XAI) decomposition
    eligibility_info = {
        "degree_eligible": degree_ok,
        "branch_eligible": branch_ok,
        "stipend_eligible": stipend_ok
    }
    xai_explanation = generate_recommendation_explanation(
        student_profile=student,
        internship=item,
        skill_score=skill_score,
        semantic_score=semantic_score,
        location_score=location_score,
        interest_score=interest_score,
        total_score=total_percent,
        matched_skills=matched,
        missing_skills=missing,
        eligibility_info=eligibility_info
    )

    return {
        **item,
        "compatibility_score": total_percent,
        "skill_score": round(skill_score * 100, 1),
        "text_similarity_score": round(semantic_score * 100, 1),
        "location_score": round(location_score * 100, 1),
        "interest_score": round(interest_score * 100, 1),
        "matched_skills": matched,
        "missing_skills": missing,
        "explanation": reasons,
        "xai_explanation": xai_explanation
    }


# ==========================================
# REST API Endpoints
# ==========================================

@app.get("/")
def home():
    return {
        "message": "InternMatch AI Intelligent Recommendation & Skill Adaptation Engine is running",
        "version": "2.0.0",
        "docs": "/docs",
        "note": "Internship records are illustrative demo data, not verified live vacancies."
    }


@app.get("/api/health")
def health():
    return {"status": "healthy", "engine_version": "2.0.0"}


@app.get("/api/internships")
def internships():
    data = load_internships()
    return {"count": len(data), "internships": data, "data_source": "illustrative_demo_data"}


@app.get("/api/model/status")
def model_status():
    """
    Returns corpus-wide ML model training metrics and learned vocabulary statistics.
    """
    return model_engine.get_model_status()


@app.post("/api/model/retrain")
def retrain_model():
    """
    Triggers re-training of the corpus-wide TF-IDF vectorizer across current internships.
    """
    metrics = model_engine.train()
    return {"message": "Model re-trained successfully", "metrics": metrics}


@app.get("/api/skills")
def list_skills():
    """
    Returns standard skill taxonomy with aliases, categories, and prerequisites
    for frontend search, autocompletion, and what-if simulation options.
    """
    return {
        "count": len(get_all_standard_skills()),
        "skills": get_all_standard_skills()
    }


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
    top_matches = ranked[:15]

    with get_db_connection() as con:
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
        "ranking_method": "45% skills (normalized) + 35% TF-IDF text similarity + 10% location + 10% interests",
        "disclaimer": "Demo records only. Compatibility is not a probability of selection."
    }


@app.post("/api/skill-gap")
def get_skill_gap(payload: SkillGapRequest):
    """
    Analyzes skill gaps for a target internship.
    Returns matched vs missing skills, prioritized into High, Medium, Low tiers.
    """
    data = load_internships()
    internship = next((x for x in data if x["id"] == payload.internship_id), None)
    if not internship:
        raise HTTPException(status_code=404, detail="Internship not found")

    result = analyze_skill_gap(payload.student_skills, internship)
    return result


@app.post("/api/simulate")
def simulate(payload: SimulationRequest):
    """
    Simulates acquiring hypothetical skills in-memory.
    Never alters or stores the hypothetical profile in SQLite.
    """
    data = load_internships()
    comparison = simulate_skill_acquisition(
        student_profile=payload.profile,
        hypothetical_skills=payload.hypothetical_skills,
        internships=data,
        rank_function=rank_one
    )
    return comparison


@app.post("/api/roadmap")
def create_roadmap(payload: RoadmapRequest):
    """
    Generates a personalized, prerequisite-aware multi-week learning roadmap
    for identified missing skills, saving it into SQLite for progress tracking.
    """
    roadmap = generate_learning_roadmap(
        missing_skills=payload.missing_skills,
        target_role=payload.target_role,
        weekly_study_hours=payload.weekly_hours
    )

    roadmap_id = None
    if payload.student_name:
        with get_db_connection() as con:
            cur = con.execute(
                "INSERT INTO saved_roadmaps (student_name, target_role, roadmap_json, created_at) VALUES (?, ?, ?, ?)",
                (
                    payload.student_name,
                    payload.target_role or "Internship Role",
                    json.dumps(roadmap),
                    datetime.now(timezone.utc).isoformat()
                )
            )
            roadmap_id = cur.lastrowid
            con.commit()

    roadmap["roadmap_id"] = roadmap_id
    return roadmap


@app.post("/api/roadmap/progress")
def update_roadmap_progress(payload: ProgressRequest):
    """
    Updates completion status of a specific week in a saved roadmap.
    """
    with get_db_connection() as con:
        con.execute(
            """
            INSERT INTO roadmap_progress (roadmap_id, week_number, is_completed, updated_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(roadmap_id, week_number) DO UPDATE SET
                is_completed = excluded.is_completed,
                updated_at = excluded.updated_at
            """,
            (
                payload.roadmap_id,
                payload.week_number,
                1 if payload.completed else 0,
                datetime.now(timezone.utc).isoformat()
            )
        )
        con.commit()

    return {"status": "success", "roadmap_id": payload.roadmap_id, "week_number": payload.week_number, "completed": payload.completed}


@app.get("/api/roadmap/{roadmap_id}")
def get_roadmap(roadmap_id: int):
    with get_db_connection() as con:
        row = con.execute(
            "SELECT id, student_name, target_role, roadmap_json, created_at FROM saved_roadmaps WHERE id = ?",
            (roadmap_id,)
        ).fetchone()

        if not row:
            raise HTTPException(status_code=404, detail="Roadmap not found")

        roadmap_data = json.loads(row[3])
        progress_rows = con.execute(
            "SELECT week_number, is_completed FROM roadmap_progress WHERE roadmap_id = ?",
            (roadmap_id,)
        ).fetchall()
        progress_map = {p[0]: bool(p[1]) for p in progress_rows}

        for week in roadmap_data.get("weeks", []):
            w_num = week.get("week_number")
            if w_num in progress_map:
                week["completed"] = progress_map[w_num]

        return {
            "id": row[0],
            "student_name": row[1],
            "target_role": row[2],
            "created_at": row[4],
            "roadmap": roadmap_data
        }


@app.get("/api/profiles/{profile_id}")
def get_profile(profile_id: int):
    with get_db_connection() as con:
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


@app.post("/api/apply")
def apply_for_internship(payload: ApplicationRequest):
    """
    Records a student's application to an internship and returns official portal redirect details.
    """
    data = load_internships()
    internship = next((x for x in data if x["id"] == payload.internship_id), None)
    if not internship:
        raise HTTPException(status_code=404, detail="Internship not found")

    applied_at = datetime.now(timezone.utc).isoformat()
    with get_db_connection() as con:
        con.execute(
            """
            INSERT INTO applied_internships (student_name, internship_id, applied_at)
            VALUES (?, ?, ?)
            ON CONFLICT(student_name, internship_id) DO UPDATE SET
                applied_at = excluded.applied_at
            """,
            (payload.student_name, payload.internship_id, applied_at)
        )
        con.commit()

    return {
        "status": "applied",
        "student_name": payload.student_name,
        "internship_id": payload.internship_id,
        "title": internship.get("title"),
        "company": internship.get("company"),
        "apply_url": internship.get("apply_url", "https://pminternship.mca.gov.in/"),
        "portal_name": internship.get("portal_name", "PM Internship Scheme (PMIS) Portal"),
        "applied_at": applied_at
    }


@app.get("/api/applications/{student_name}")
def get_student_applications(student_name: str):
    """
    Retrieves the list of internships a student has officially applied to.
    """
    with get_db_connection() as con:
        rows = con.execute(
            "SELECT internship_id, applied_at FROM applied_internships WHERE student_name = ?",
            (student_name,)
        ).fetchall()
        return {
            "student_name": student_name,
            "count": len(rows),
            "applications": [{"internship_id": r[0], "applied_at": r[1]} for r in rows]
        }


@app.get("/api/internships/live-status")
def get_live_internships_status():
    """
    Returns the real-time live synchronization health and dataset status.
    """
    combined = live_feed_service.get_combined_internships()
    live_only = [x for x in combined if x.get("is_live")]
    pm_scheme_count = len([x for x in combined if x.get("is_pm_scheme")])
    return {
        "status": "healthy",
        "total_active_internships": len(combined),
        "live_streamed_count": len(live_only),
        "pm_scheme_count": pm_scheme_count,
        "sync_metadata": get_sync_status()
    }


@app.post("/api/internships/sync")
def trigger_live_sync():
    """
    Manually triggers real-time data ingestion across public tech APIs and official PMIS feeds,
    updating SQLite and retraining the recommendation model.
    """
    result = live_feed_service.sync()
    return {
        "message": "Live feed synchronization completed successfully",
        "result": result
    }
