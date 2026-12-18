from typing import Dict, List


def build_workout_prompt(days: int, equipment: List[str], profile: Dict[str, str]) -> str:
    return (
        f"Trainer Mode: Create a {days}-day split for: "
        f"{profile['goals']} with {equipment} equipment."
    )


def build_meal_prompt(profile: Dict[str, str]) -> str:
    return (
        f"Nutritionist Mode: 7-day plan for {profile['goals']}. "
        f"Prefs: {profile['preferences']}. Restric: {profile['restrictions']}."
    )


def build_food_analysis_prompt() -> str:
    return "Analyze macros and calories in this food image."


def build_recovery_prompt(profile: Dict[str, str]) -> str:
    return (
        f"Coach Mode: Suggest recovery tips for someone sleeping "
        f"{profile['sleep_hours']} hours with this routine: {profile['routines']}"
    )


def build_health_insight_prompt(query: str) -> str:
    return f"Answer using science: {query}"
