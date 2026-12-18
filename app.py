import streamlit as st

from backend.gemini_service import is_api_configured
from backend.state import init_session_state
from frontend.components import (
    inject_scroll_animations,
    render_feature_showcase,
    render_footer,
    render_hero,
    render_navbar,
)
from frontend.sections import (
    render_assessment_section,
    render_food_analysis_section,
    render_insights_section,
    render_meal_section,
    render_recovery_section,
    render_workout_section,
)
from frontend.styles import inject_global_styles

st.set_page_config(
    page_title="Pure Fit | AI Performance Coach",
    layout="wide",
    page_icon="⚡",
    initial_sidebar_state="collapsed",
)

init_session_state()

inject_global_styles()
render_navbar()

render_hero(st.session_state.health_profile)
render_feature_showcase()

render_assessment_section()
render_workout_section()
render_meal_section()
render_food_analysis_section()
render_recovery_section()
render_insights_section()

render_footer(is_api_configured())
inject_scroll_animations()
