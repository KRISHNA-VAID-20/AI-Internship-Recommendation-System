"""
What-If Internship Simulator Module
Simulates counterfactual skill acquisition in-memory without modifying the SQLite student database.
Compares before-and-after recommendation scores, newly unlocked opportunities, and attributes
exact improvements to the specific hypothetical skills added.
"""

from copy import deepcopy
from typing import Dict, List, Any, Optional
try:
    from backend.app.skill_normalizer import normalize_skill, normalize_skills
except ImportError:
    from app.skill_normalizer import normalize_skill, normalize_skills


def simulate_skill_acquisition(
    student_profile: Any,
    hypothetical_skills: List[str],
    internships: List[Dict[str, Any]],
    rank_function: Any
) -> Dict[str, Any]:
    """
    Executes a counterfactual recommendation simulation:
    1. Evaluates baseline ranking using current profile.
    2. Clones profile strictly in-memory and appends hypothetical skills.
    3. Evaluates simulated ranking using augmented profile.
    4. Computes score deltas, unlocked roles, and skill attributions.
    """
    norm_hypothetical = normalize_skills(hypothetical_skills)
    current_skills_norm = normalize_skills(student_profile.skills)
    
    # Filter out skills the student already possesses
    truly_new_hypothetical = [s for s in norm_hypothetical if s not in current_skills_norm]

    # Baseline evaluation
    baseline_results: Dict[int, Dict[str, Any]] = {}
    for item in internships:
        res = rank_function(student_profile, item)
        if res is not None:
            baseline_results[item["id"]] = res

    # Create temporary in-memory clone of student profile
    # Never write this clone to SQLite!
    simulated_profile = deepcopy(student_profile)
    simulated_profile.skills = list(set(current_skills_norm + truly_new_hypothetical))

    # Simulated evaluation
    simulated_results: Dict[int, Dict[str, Any]] = {}
    for item in internships:
        res = rank_function(simulated_profile, item)
        if res is not None:
            simulated_results[item["id"]] = res

    # Comparison analysis
    comparison_table: List[Dict[str, Any]] = []
    newly_unlocked = []
    significantly_improved = []
    improved = []
    unchanged = []

    all_item_ids = sorted(list(set(list(baseline_results.keys()) + list(simulated_results.keys()))))

    for item_id in all_item_ids:
        base = baseline_results.get(item_id)
        sim = simulated_results.get(item_id)
        item_data = next((x for x in internships if x["id"] == item_id), None)
        if not item_data:
            continue

        base_score = base["compatibility_score"] if base else 0.0
        sim_score = sim["compatibility_score"] if sim else 0.0
        delta = round(sim_score - base_score, 1)

        # Attribute which hypothetical skills drove the score increase
        internship_reqs = set(normalize_skills(item_data.get("skills", [])))
        driving_skills = [s for s in truly_new_hypothetical if s in internship_reqs]

        # Status categorization
        if base is None and sim is not None:
            status = "Newly Unlocked"
            newly_unlocked.append(item_data["title"])
        elif delta >= 10.0:
            status = "Significantly Improved"
            significantly_improved.append(item_data["title"])
        elif delta > 0.1:
            status = "Improved"
            improved.append(item_data["title"])
        else:
            status = "Unchanged"
            unchanged.append(item_data["title"])

        comparison_table.append({
            "internship_id": item_id,
            "title": item_data.get("title"),
            "company": item_data.get("company"),
            "sector": item_data.get("sector"),
            "location": item_data.get("location"),
            "stipend": item_data.get("stipend"),
            "current_score": base_score,
            "simulated_score": sim_score,
            "delta": delta,
            "status": status,
            "driving_skills": driving_skills,
            "simulated_skill_matches": sim.get("matched_skills", []) if sim else []
        })

    # Sort comparison table by highest delta descending, then simulated score
    comparison_table.sort(key=lambda x: (x["delta"], x["simulated_score"]), reverse=True)

    max_boost = max([x["delta"] for x in comparison_table], default=0.0)
    avg_boost = (
        round(sum(x["delta"] for x in comparison_table) / max(len(comparison_table), 1), 1)
        if comparison_table else 0.0
    )

    return {
        "student_name": student_profile.name,
        "current_skills": current_skills_norm,
        "hypothetical_skills_tested": truly_new_hypothetical,
        "summary": {
            "total_simulated": len(comparison_table),
            "improved_count": len(significantly_improved) + len(improved),
            "newly_unlocked_count": len(newly_unlocked),
            "max_score_boost": max_boost,
            "avg_score_boost": avg_boost
        },
        "comparison_table": comparison_table,
        "takeaway": (
            f"Learning {', '.join(truly_new_hypothetical)} improves your match for {len(improved) + len(significantly_improved)} internships, with a maximum boost of +{max_boost}%."
            if truly_new_hypothetical else "Select one or more new skills to simulate recommendation improvements."
        )
    }
