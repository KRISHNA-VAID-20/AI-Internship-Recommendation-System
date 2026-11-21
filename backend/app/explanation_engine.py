"""
Explainable AI (XAI) Recommendation Explanation Engine
Decomposes hybrid recommendation scores into transparent, mathematically grounded
positive drivers, negative/growth drivers, and granular factor contributions.
"""

from typing import Dict, List, Any


def generate_recommendation_explanation(
    student_profile: Any,
    internship: Dict[str, Any],
    skill_score: float,
    semantic_score: float,
    location_score: float,
    interest_score: float,
    total_score: float,
    matched_skills: List[str],
    missing_skills: List[str],
    eligibility_info: Dict[str, bool]
) -> Dict[str, Any]:
    """
    Produces transparent algorithmic explanations without LLM hallucinations.
    Directly reflects the 45/35/10/10 hybrid formula.
    """
    positive_drivers: List[str] = []
    growth_areas: List[str] = []

    # 1. Skill Overlap (45% weight)
    skill_points = round(skill_score * 45.0, 1)
    if matched_skills:
        skill_text = ", ".join(matched_skills[:4])
        if len(matched_skills) > 4:
            skill_text += f" (+{len(matched_skills)-4} more)"
        positive_drivers.append(
            f"Strong skill match (+{skill_points}/45 pts): Satisfies key requirements including {skill_text}."
        )
    else:
        growth_areas.append("No direct overlap with required technical skills (0/45 pts earned).")

    if missing_skills:
        missing_preview = ", ".join(missing_skills[:3])
        if len(missing_skills) > 3:
            missing_preview += f" and {len(missing_skills)-3} others"
        growth_areas.append(
            f"Skill gaps (-{round((1.0 - skill_score) * 45.0, 1)} pts opportunity): Missing {missing_preview}."
        )

    # 2. Semantic Text Similarity (35% weight)
    semantic_points = round(semantic_score * 35.0, 1)
    if semantic_score >= 0.35:
        positive_drivers.append(
            f"High textual profile relevance (+{semantic_points}/35 pts): Academic branch, degrees, and interests closely match the role description."
        )
    elif semantic_score >= 0.15:
        positive_drivers.append(
            f"Moderate profile alignment (+{semantic_points}/35 pts): General relevance to role duties and sector vocabulary."
        )
    else:
        growth_areas.append(
            f"Low semantic similarity ({round(semantic_score * 100, 1)}%): Profile summary has low keyword correlation with role responsibilities."
        )

    # 3. Location Compatibility (10% weight)
    location_points = round(location_score * 10.0, 1)
    if location_score > 0.5:
        loc_desc = "Remote flexibility" if internship.get("location", "").lower() == "remote" else f"Preferred city match ({internship.get('location')})"
        positive_drivers.append(f"Location match (+10.0/10 pts): {loc_desc}.")
    else:
        growth_areas.append(
            f"Location divergence (0/10 pts): Position is located in {internship.get('location')}."
        )

    # 4. Sector / Interest Match (10% weight)
    interest_points = round(interest_score * 10.0, 1)
    if interest_score > 0.5:
        positive_drivers.append(
            f"Sector interest match (+10.0/10 pts): Role in '{internship.get('sector')}' aligns with candidate interests."
        )
    else:
        growth_areas.append(
            f"Sector divergence (0/10 pts): Role belongs to '{internship.get('sector')}' which is not in candidate's specified interests."
        )

    # Factor contributions breakdown table
    breakdown = {
        "skills": {
            "weight_pct": 45,
            "raw_metric": round(skill_score * 100, 1),
            "points_earned": skill_points,
            "max_points": 45.0
        },
        "semantic_similarity": {
            "weight_pct": 35,
            "raw_metric": round(semantic_score * 100, 1),
            "points_earned": semantic_points,
            "max_points": 35.0
        },
        "location": {
            "weight_pct": 10,
            "raw_metric": round(location_score * 100, 1),
            "points_earned": location_points,
            "max_points": 10.0
        },
        "interests": {
            "weight_pct": 10,
            "raw_metric": round(interest_score * 100, 1),
            "points_earned": interest_points,
            "max_points": 10.0
        }
    }

    return {
        "overall_compatibility": round(total_score, 1),
        "positive_drivers": positive_drivers,
        "growth_areas": growth_areas,
        "factor_breakdown": breakdown,
        "eligibility_verified": eligibility_info
    }
