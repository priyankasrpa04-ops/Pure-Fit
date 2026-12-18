import streamlit as st

DEFAULT_HEALTH_PROFILE = {
    "goals": "Lose 10 pounds and gain muscle",
    "conditions": "None",
    "routines": "Sedentary, 2 days of walking",
    "preferences": "High protein, Vegetarian",
    "restrictions": "No dairy",
    "sleep_hours": "7",
    "stress_level": "Medium",
}

DEFAULT_AI_OUTPUTS = {
    "workout": None,
    "meal": None,
    "analysis": None,
    "recovery": None,
    "insights": None,
    "insights_query": None,
}


def init_session_state() -> None:
    if "health_profile" not in st.session_state:
        st.session_state.health_profile = dict(DEFAULT_HEALTH_PROFILE)

    if "ai_outputs" not in st.session_state:
        st.session_state.ai_outputs = dict(DEFAULT_AI_OUTPUTS)
