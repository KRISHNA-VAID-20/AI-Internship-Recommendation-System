"""
Intelligent Skill Gap Analyzer Module
Compares student skills against internship requirements, identifying matched skills,
missing skills, match percentages, and prioritized skill gaps (High / Medium / Low).
"""

from typing import Dict, List, Any, Optional
try:
    from backend.app.skill_normalizer import normalize_skill, normalize_skills, get_prerequisites
except ImportError:
    from app.skill_normalizer import normalize_skill, normalize_skills, get_prerequisites


def _assign_skill_priority(skill: str, internship: Dict[str, Any]) -> Dict[str, str]:
    """
    Principled priority assignment based on:
    1. Title alignment: Is the skill explicitly part of the internship title or primary sector?
    2. Prerequisite dependency: Is this skill a foundational prerequisite for other required skills?
    3. Position in required list: First 2 listed skills are considered primary core competencies.
    """
    norm_skill = normalize_skill(skill)
    title_words = internship.get("title", "").lower()
    sector = internship.get("sector", "").lower()
    req_skills = [normalize_skill(s) for s in internship.get("skills", [])]

    # Rule 1: High Priority if skill appears in title or is primary sector pillar
    if norm_skill.lower() in title_words or (norm_skill.lower() in sector and norm_skill.lower() != "ai"):
        return {
            "priority": "High",
            "reason": f"Essential core competency explicitly featured in the '{internship.get('title')}' role."
        }

    # Rule 2: High Priority if this skill is a prerequisite for other required skills
    dependents = [s for s in req_skills if norm_skill in get_prerequisites(s)]
    if dependents:
        return {
            "priority": "High",
            "reason": f"Foundational prerequisite required before mastering {', '.join(dependents)}."
        }

    # Rule 3: High Priority if it is one of the top 2 primary requirements
    if req_skills and norm_skill in req_skills[:2]:
        return {
            "priority": "High",
            "reason": "Primary technical requirement listed first by employer."
        }

    # Rule 4: Low Priority for soft skills or secondary utilities
    if norm_skill in ["Communication", "Excel", "Documentation", "Testing"]:
        return {
            "priority": "Low",
            "reason": "Supporting professional tool or secondary skill that can be acquired on the job."
        }

    # Rule 5: Default Medium Priority
    return {
        "priority": "Medium",
        "reason": "Important functional skill that enhances day-to-day internship deliverables."
    }


def analyze_skill_gap(student_skills: List[str], internship: Dict[str, Any]) -> Dict[str, Any]:
    """
    Analyzes the skill gap between a student and an internship.
    Returns structured metrics, categorized matched/missing skills, and priority tiers.
    """
    normalized_student = set(normalize_skills(student_skills))
    raw_required = internship.get("skills", [])
    normalized_required = normalize_skills(raw_required)

    matched = []
    missing = []

    for req in normalized_required:
        if req in normalized_student:
            matched.append(req)
        else:
            p_info = _assign_skill_priority(req, internship)
            missing.append({
                "skill": req,
                "priority": p_info["priority"],
                "reason": p_info["reason"]
            })

    # Sort missing skills: High -> Medium -> Low
    priority_order = {"High": 0, "Medium": 1, "Low": 2}
    missing.sort(key=lambda x: priority_order.get(x["priority"], 3))

    total_required = len(normalized_required)
    matched_count = len(matched)
    missing_count = len(missing)
    match_percentage = round((matched_count / max(total_required, 1)) * 100, 1)

    return {
        "internship_id": internship.get("id"),
        "internship_title": internship.get("title"),
        "company": internship.get("company"),
        "sector": internship.get("sector"),
        "total_required_skills": total_required,
        "matched_count": matched_count,
        "missing_count": missing_count,
        "skill_match_percentage": match_percentage,
        "matched_skills": matched,
        "missing_skills": missing,
        "high_priority_missing": [m["skill"] for m in missing if m["priority"] == "High"],
        "medium_priority_missing": [m["skill"] for m in missing if m["priority"] == "Medium"],
        "low_priority_missing": [m["skill"] for m in missing if m["priority"] == "Low"],
        "readiness_verdict": (
            "Ready to Apply" if match_percentage >= 75
            else "Moderate Skill Alignment" if match_percentage >= 40
            else "Significant Skill Development Recommended"
        )
    }
