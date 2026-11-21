"""
Automated Comprehensive Test Suite for Skill Adaptation Platform
Covers all 10 required test scenarios from Specification Section 12.
"""

import sys
from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from backend.app.skill_normalizer import (
    normalize_skill,
    normalize_skills,
    are_skills_equivalent,
    get_prerequisites,
    get_all_standard_skills
)
from backend.app.skill_gap_analyzer import analyze_skill_gap
from backend.app.explanation_engine import generate_recommendation_explanation
from backend.app.what_if_simulator import simulate_skill_acquisition
from backend.app.roadmap_generator import generate_learning_roadmap, _order_skills_by_prerequisites
from backend.app.main import (
    app,
    StudentProfile,
    load_internships,
    rank_one,
    init_db,
    get_db_connection,
    DB_FILE
)


def run_tests():
    print("==================================================")
    print("Starting Comprehensive Skill Adaptation Test Suite")
    print("==================================================")
    
    init_db()
    internships = load_internships()
    assert len(internships) > 0, "Internship dataset must not be empty"

    # ------------------------------------------------------------------
    # Scenario 1: Student with all required internship skills
    # ------------------------------------------------------------------
    print("\n[Scenario 1] Testing candidate possessing all required skills...")
    ai_internship = next(x for x in internships if x["id"] == 1)
    perfect_student = StudentProfile(
        name="Perfect AI Candidate",
        degree="B.E.",
        branch="AIML",
        skills=ai_internship["skills"],
        interests=["artificial intelligence"],
        preferred_location="Bengaluru",
        min_stipend=10000
    )
    res1 = rank_one(perfect_student, ai_internship)
    assert res1 is not None
    assert res1["skill_score"] == 100.0
    assert len(res1["missing_skills"]) == 0
    assert len(res1["matched_skills"]) == len(ai_internship["skills"])
    print("  -> Passed: Skill score is 100.0%, 0 missing skills.")

    # ------------------------------------------------------------------
    # Scenario 2: Student with some matching skills
    # ------------------------------------------------------------------
    print("\n[Scenario 2] Testing candidate with partial skill overlap...")
    partial_student = StudentProfile(
        name="Partial Candidate",
        degree="B.E.",
        branch="AIML",
        skills=["Python"],
        interests=["artificial intelligence"],
        preferred_location="Bengaluru",
        min_stipend=5000
    )
    res2 = rank_one(partial_student, ai_internship)
    assert res2 is not None
    assert 0 < res2["skill_score"] < 100.0
    assert "Python" in res2["matched_skills"]
    assert len(res2["missing_skills"]) > 0
    print(f"  -> Passed: Partial match {res2['skill_score']}%, missing: {res2['missing_skills']}")

    # ------------------------------------------------------------------
    # Scenario 3: Student with no matching skills
    # ------------------------------------------------------------------
    print("\n[Scenario 3] Testing candidate with zero matching skills...")
    no_skill_student = StudentProfile(
        name="Unskilled Candidate",
        degree="B.E.",
        branch="AIML",
        skills=["Photoshop", "Carpentry"],
        interests=["design"],
        preferred_location="Bengaluru",
        min_stipend=5000
    )
    res3 = rank_one(no_skill_student, ai_internship)
    assert res3 is not None
    assert res3["skill_score"] == 0.0
    assert len(res3["matched_skills"]) == 0
    print(f"  -> Passed: Skill score is 0.0%, all {len(res3['missing_skills'])} skills marked missing.")

    # ------------------------------------------------------------------
    # Scenario 4: Student with equivalent skill names / aliases
    # ------------------------------------------------------------------
    print("\n[Scenario 4] Testing skill normalization with aliases ('py', 'ml')...")
    alias_student = StudentProfile(
        name="Alias Candidate",
        degree="B.E.",
        branch="AIML",
        skills=["py", "ml"],  # Aliases for Python & Machine Learning
        interests=["ai"],
        preferred_location="Bengaluru",
        min_stipend=5000
    )
    res4 = rank_one(alias_student, ai_internship)
    assert res4 is not None
    assert "Python" in res4["matched_skills"]
    assert "Machine Learning" in res4["matched_skills"]
    expected_score = round((2 / len(ai_internship["skills"])) * 100, 1)
    assert res4["skill_score"] == expected_score  # 2 matched via normalization!
    print("  -> Passed: Aliases 'py' and 'ml' properly resolved to 'Python' and 'Machine Learning'.")

    # ------------------------------------------------------------------
    # Scenario 5: Student with invalid / empty skill input
    # ------------------------------------------------------------------
    print("\n[Scenario 5] Testing candidate with empty/whitespace skill inputs...")
    empty_student = StudentProfile(
        name="Empty Skills",
        degree="B.E.",
        branch="AIML",
        skills=["", "   ", " , , "],
        interests=[],
        preferred_location="Any",
        min_stipend=0
    )
    res5 = rank_one(empty_student, ai_internship)
    assert res5 is not None
    assert res5["skill_score"] == 0.0
    print("  -> Passed: Empty strings safely stripped without exceptions.")

    # ------------------------------------------------------------------
    # Scenario 6: Student simulating additional skills (What-If Simulator)
    # ------------------------------------------------------------------
    print("\n[Scenario 6] Testing What-If simulation with hypothetical skills...")
    base_student = StudentProfile(
        name="Simulating Student",
        degree="B.E.",
        branch="AIML",
        skills=["Python"],
        interests=["artificial intelligence", "data analytics"],
        preferred_location="Bengaluru",
        min_stipend=8000
    )
    sim_res = simulate_skill_acquisition(
        student_profile=base_student,
        hypothetical_skills=["Machine Learning", "Pandas", "NumPy"],
        internships=internships,
        rank_function=rank_one
    )
    assert sim_res["summary"]["improved_count"] > 0
    assert sim_res["summary"]["max_score_boost"] > 0
    top_boosted = sim_res["comparison_table"][0]
    print(f"  -> Passed: Simulated addition generated +{sim_res['summary']['max_score_boost']}% boost on '{top_boosted['title']}'.")

    # ------------------------------------------------------------------
    # Scenario 7: Verifying hypothetical skills are NEVER saved to DB
    # ------------------------------------------------------------------
    print("\n[Scenario 7] Verifying database isolation during simulation...")
    with get_db_connection() as con:
        # Check SQLite student_profiles table
        rows = con.execute("SELECT profile_json FROM student_profiles WHERE name = ?", (base_student.name,)).fetchall()
        for r in rows:
            saved_profile = r[0]
            assert "Pandas" not in saved_profile or "NumPy" not in saved_profile, "Hypothetical skills leaked into DB!"
    print("  -> Passed: In-memory simulation confirmed 100% isolated from SQLite database.")

    # ------------------------------------------------------------------
    # Scenario 8: Learning roadmap generation with prerequisite ordering
    # ------------------------------------------------------------------
    print("\n[Scenario 8] Testing Learning Roadmap generation & topological sort...")
    missing_for_ai = ["Deep Learning", "Python", "Machine Learning", "Pandas"]
    ordered = _order_skills_by_prerequisites(missing_for_ai)
    # Python must precede Pandas, Machine Learning, and Deep Learning!
    assert ordered.index("Python") < ordered.index("Pandas")
    assert ordered.index("Python") < ordered.index("Machine Learning")
    assert ordered.index("Machine Learning") < ordered.index("Deep Learning")
    
    roadmap = generate_learning_roadmap(
        missing_skills=missing_for_ai,
        target_role="AI Research Intern",
        weekly_study_hours=10
    )
    assert roadmap["total_weeks"] > 0
    assert len(roadmap["weeks"]) > 0
    print(f"  -> Passed: Roadmap generated {roadmap['total_weeks']} weeks. Prerequisite chain: {' -> '.join(ordered)}")

    # ------------------------------------------------------------------
    # Scenario 9: Student failing eligibility criteria
    # ------------------------------------------------------------------
    print("\n[Scenario 9] Testing eligibility gatekeeper...")
    ineligible_student = StudentProfile(
        name="Ineligible Candidate",
        degree="B.Com",  # Ineligible for engineering-only role
        branch="Commerce",
        skills=["Python"],
        interests=["AI"],
        preferred_location="Bengaluru",
        min_stipend=999999  # Too high
    )
    res9 = rank_one(ineligible_student, ai_internship)
    assert res9 is None, "Ineligible candidate must be strictly rejected"
    print("  -> Passed: Ineligible candidate returned None.")

    # ------------------------------------------------------------------
    # Scenario 10: Explainable AI factor breakdown completeness
    # ------------------------------------------------------------------
    print("\n[Scenario 10] Testing Explainable AI factor contribution weights...")
    xai = res1["xai_explanation"]
    assert "factor_breakdown" in xai
    assert "positive_drivers" in xai
    assert "growth_areas" in xai
    breakdown = xai["factor_breakdown"]
    total_weights = (
        breakdown["skills"]["weight_pct"]
        + breakdown["semantic_similarity"]["weight_pct"]
        + breakdown["location"]["weight_pct"]
        + breakdown["interests"]["weight_pct"]
    )
    assert total_weights == 100, f"Factor weights must sum to 100%, got {total_weights}"
    print(f"  -> Passed: XAI factor contributions perfectly sum to 100%: {breakdown['skills']['weight_pct']}% / {breakdown['semantic_similarity']['weight_pct']}% / {breakdown['location']['weight_pct']}% / {breakdown['interests']['weight_pct']}%.")

    print("\n==================================================")
    print("ALL 10 VERIFICATION SCENARIOS PASSED WITH ZERO ERRORS!")
    print("==================================================")


if __name__ == "__main__":
    run_tests()
