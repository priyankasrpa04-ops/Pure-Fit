import html
from PIL import Image
import streamlit as st

from backend.gemini_service import get_gemini_response, input_image_setup
from backend.prompts import (
    build_food_analysis_prompt,
    build_health_insight_prompt,
    build_meal_prompt,
    build_recovery_prompt,
    build_workout_prompt,
)
from frontend.components import render_empty_output, render_section_header
from frontend.infographics import (
    infographic_meal_matrix,
    infographic_plate_scan,
    infographic_profile_hub,
    infographic_recovery_wave,
    infographic_science_graph,
    infographic_workout_split,
)


def _esc(value: object) -> str:
    return html.escape(str(value or ""))


def render_assessment_section() -> None:
    profile = st.session_state.health_profile

    with st.container(key="section_assessment"):
        render_section_header(
            anchor_id="assessment",
            step_label="MODULE 01 • CALIBRATION",
            title="Goal & Lifestyle Assessment",
            subtitle="Define your targets, baseline routine, nutrition preferences, and sleep rhythm to calibrate every plan.",
            status_label="Sleep Baseline",
            status_value=f"{profile['sleep_hours']} hrs/night",
            icon_name="target",
        )

        col_form, col_hud = st.columns([1.35, 0.95], gap="large")

        with col_form:
            with st.form("profile_form"):
                c1, c2 = st.columns(2)
                with c1:
                    goals = st.text_area("Primary Goals", value=profile["goals"], height=96)
                    routines = st.text_area("Current Routine/Level", value=profile["routines"], height=96)
                    conditions = st.text_input("Medical Conditions", value=profile["conditions"])
                with c2:
                    prefs = st.text_area("Food Preferences", value=profile["preferences"], height=96)
                    restric = st.text_area("Dietary Restrictions", value=profile["restrictions"], height=96)
                    sleep = st.select_slider(
                        "Avg Sleep Hours",
                        options=["<5", "6", "7", "8", "9+"],
                        value=profile["sleep_hours"],
                    )

                submitted = st.form_submit_button("Update Pure Fit Profile")
                if submitted:
                    st.session_state.health_profile.update(
                        {
                            "goals": goals,
                            "routines": routines,
                            "conditions": conditions,
                            "preferences": prefs,
                            "restrictions": restric,
                            "sleep_hours": sleep,
                        }
                    )
                    st.session_state["_profile_just_updated"] = True
                    st.rerun()

            if st.session_state.pop("_profile_just_updated", False):
                st.success("Profile Analyzed! Your plans will now be tailored.")

        with col_hud:
            st.html(
                f"""
<div class="pf-hud-card pf-reveal pf-reveal-css">
  <div class="pf-tele-top">
    <span class="pf-tele-tag">Athlete Telemetry HUD</span>
    <span class="pf-tele-badge">ACTIVE PROFILE</span>
  </div>
  <div style="margin-bottom: 14px;">{infographic_profile_hub(compact=False)}</div>
  <div class="pf-hud-grid">
    <div class="pf-pill-metric">
      <div class="pf-pill-metric-label">Current Routine</div>
      <div class="pf-pill-metric-val">{_esc(profile['routines'])}</div>
    </div>
    <div class="pf-pill-metric">
      <div class="pf-pill-metric-label">Sleep Target</div>
      <div class="pf-pill-metric-val" style="color: var(--accent-lime);">{_esc(profile['sleep_hours'])} hrs / night</div>
    </div>
    <div class="pf-pill-metric">
      <div class="pf-pill-metric-label">Food Preferences</div>
      <div class="pf-pill-metric-val">{_esc(profile['preferences'])}</div>
    </div>
    <div class="pf-pill-metric">
      <div class="pf-pill-metric-label">Restrictions</div>
      <div class="pf-pill-metric-val">{_esc(profile['restrictions'])}</div>
    </div>
  </div>
  <div class="pf-pill-metric" style="margin-top: 10px;">
    <div class="pf-pill-metric-label">Medical Conditions</div>
    <div class="pf-pill-metric-val">{_esc(profile['conditions'])}</div>
  </div>
</div>
"""
            )


def render_workout_section() -> None:
    profile = st.session_state.health_profile

    with st.container(key="section_workout"):
        render_section_header(
            anchor_id="workout",
            step_label="MODULE 02 • STRENGTH",
            title="AI Workout Architect",
            subtitle="Select your available equipment and weekly training frequency to generate a custom split.",
            status_label="Target Goal",
            status_value=profile["goals"][:42] + ("..." if len(profile["goals"]) > 42 else ""),
            icon_name="fitness_center",
            lime_badge=True,
        )

        col_out, col_ctrl = st.columns([1.65, 1], gap="large")

        with col_ctrl:
            with st.container(key="panel_workout_ctrl"):
                st.html(
                    f"""
<div style="margin-bottom: 14px;">
  <div class="pf-tele-tag" style="color: #D9FF00; margin-bottom: 8px;">TRAINING PARAMETERS</div>
  {infographic_workout_split(compact=False)}
</div>
"""
                )
                equipment = st.multiselect(
                    "Available Equipment",
                    ["Full Gym", "Dumbbells", "Bodyweight", "Bands"],
                    key="workout_equipment",
                )
                days = st.slider("Days per week", 1, 7, 3, key="workout_days")

                eq_label = ", ".join(equipment) if equipment else "Bodyweight / Flexible"
                st.html(
                    f"""
<div class="pf-tag-strip" style="margin-top: 10px;">
  <span class="pf-tag"><span class="dot-v"></span> {days} Days / Week</span>
  <span class="pf-tag"><span class="dot-l"></span> {_esc(eq_label)}</span>
</div>
"""
                )

                if st.button("Generate My Workout Plan", key="btn_workout"):
                    with st.spinner("Building your split..."):
                        prompt = build_workout_prompt(days, equipment, profile)
                        st.session_state.ai_outputs["workout"] = get_gemini_response(prompt)

        with col_out:
            with st.container(key="panel_output_workout"):
                st.html(
                    """
<div class="pf-tele-top" style="margin-bottom: 12px;">
  <span class="pf-tele-tag">GENERATED TRAINING BLUEPRINT</span>
  <span class="pf-tele-badge">TRAINER MODE</span>
</div>
"""
                )
                workout_plan = st.session_state.ai_outputs.get("workout")
                if workout_plan:
                    st.markdown(workout_plan)
                else:
                    render_empty_output(
                        badge="READY TO BUILD",
                        title="Your Custom Split Appears Here",
                        copy="Choose your equipment and weekly training days on the right, then click Generate My Workout Plan.",
                    )


def render_meal_section() -> None:
    profile = st.session_state.health_profile

    with st.container(key="section_meal"):
        render_section_header(
            anchor_id="meal",
            step_label="MODULE 03 • NUTRITION",
            title="7-Day Meal Matrix",
            subtitle="A full-week nutrition blueprint tuned to your goals, food preferences, and dietary restrictions.",
            status_label="Dietary Mode",
            status_value=profile["preferences"][:34] + ("..." if len(profile["preferences"]) > 34 else ""),
            icon_name="restaurant",
        )

        col_info, col_action = st.columns([1.15, 1.85], gap="large")

        with col_info:
            with st.container(key="panel_meal_bar"):
                st.html(
                    f"""
<div style="margin-bottom: 14px;">{infographic_meal_matrix(compact=False)}</div>
<div class="pf-tag-strip" style="margin-bottom: 12px;">
  <span class="pf-tag"><span class="dot-l"></span> Goal: {_esc(profile['goals'])}</span>
  <span class="pf-tag"><span class="dot-v"></span> Prefs: {_esc(profile['preferences'])}</span>
  <span class="pf-tag"><span class="dot-v"></span> Restrictions: {_esc(profile['restrictions'])}</span>
</div>
"""
                )
                if st.button("Generate Weekly Meal Plan", key="btn_meal"):
                    with st.spinner("Optimizing macros..."):
                        prompt = build_meal_prompt(profile)
                        st.session_state.ai_outputs["meal"] = get_gemini_response(prompt)

        with col_action:
            with st.container(key="panel_output_meal"):
                st.html(
                    """
<div class="pf-tele-top" style="margin-bottom: 12px;">
  <span class="pf-tele-tag">7-DAY NUTRITION PROTOCOL</span>
  <span class="pf-tele-badge">NUTRITIONIST MODE</span>
</div>
"""
                )
                meal_plan = st.session_state.ai_outputs.get("meal")
                if meal_plan:
                    st.markdown(meal_plan)
                else:
                    render_empty_output(
                        badge="MACRO ENGINE STANDBY",
                        title="Generate Your 7-Day Meal Plan",
                        copy="Click Generate Weekly Meal Plan on the left to craft a personalized weekly menu around your preferences and restrictions.",
                    )


def render_food_analysis_section() -> None:
    with st.container(key="section_analysis"):
        render_section_header(
            anchor_id="analysis",
            step_label="MODULE 04 • VISION SCAN",
            title="Instant Food Analysis",
            subtitle="Snap or upload a meal photo to estimate calories, protein, carbs, and fats from any plate.",
            status_label="Formats",
            status_value="JPG • JPEG • PNG • WEBP",
            icon_name="photo_camera",
            lime_badge=True,
        )

        col_cam, col_res = st.columns([1, 1.35], gap="large")

        with col_cam:
            with st.container(key="panel_analysis_cam"):
                st.html(
                    f"""
<div style="margin-bottom: 12px;">
  <div class="pf-tele-tag" style="color: #D9FF00; margin-bottom: 8px;">PLATE VIEWFINDER</div>
  {infographic_plate_scan(compact=False)}
</div>
"""
                )
                uploaded_file = st.file_uploader(
                    "Snap a photo of your meal",
                    type=["jpg", "jpeg", "png", "webp"],
                    key="food_uploader",
                )
                if uploaded_file:
                    with st.spinner("Loading Image..."):
                        st.image(Image.open(uploaded_file), use_container_width=True)
                    if st.button("Analyze Plate", key="btn_analyze_plate"):
                        with st.spinner("Analyzing Plate..."):
                            img_data = input_image_setup(uploaded_file)
                            prompt = build_food_analysis_prompt()
                            st.session_state.ai_outputs["analysis"] = get_gemini_response(
                                prompt, img_data
                            )

        with col_res:
            with st.container(key="panel_output_analysis"):
                st.html(
                    """
<div class="pf-tele-top" style="margin-bottom: 12px;">
  <span class="pf-tele-tag">NUTRITIONAL TELEMETRY BREAKDOWN</span>
  <span class="pf-tele-badge">VISION SCANNER</span>
</div>
"""
                )
                analysis_output = st.session_state.ai_outputs.get("analysis")
                if analysis_output:
                    st.markdown(analysis_output)
                else:
                    render_empty_output(
                        badge="AWAITING PLATE IMAGE",
                        title="Macro & Calorie Breakdown",
                        copy="Upload a photo of any meal on the left and press Analyze Plate for an instant nutritional breakdown.",
                    )


def render_recovery_section() -> None:
    profile = st.session_state.health_profile

    with st.container(key="section_recovery"):
        render_section_header(
            anchor_id="recovery",
            step_label="MODULE 05 • RECOVERY",
            title="Recovery & Human Optimization",
            subtitle="Targeted sleep, soreness, and nervous-system recovery protocols tailored to your daily schedule.",
            status_label="Avg Sleep",
            status_value=f"{profile['sleep_hours']} hours",
            icon_name="bedtime",
            centered=True,
        )

        sleep_pct_map = {"<5": 48, "6": 70, "7": 84, "8": 98, "9+": 100}
        sleep_pct = sleep_pct_map.get(profile["sleep_hours"], 84)

        col_rec, col_diag = st.columns([1.45, 1], gap="large")

        with col_diag:
            with st.container(key="panel_recovery_diag"):
                st.html(
                    f"""
<div class="pf-tele-top">
  <span class="pf-tele-tag">CIRCADIAN &amp; LOAD DIAGNOSTIC</span>
</div>
<div style="margin-bottom: 14px;">{infographic_recovery_wave(compact=False)}</div>
<div style="margin: 8px 0 14px 0;">
  <div style="display: flex; justify-content: space-between; font-size: 0.86rem; margin-bottom: 6px;">
    <span style="color: var(--text-secondary);">Sleep vs 8h Benchmark</span>
    <span style="font-family: var(--font-mono); color: var(--accent-lime); font-weight: 700;">{_esc(profile['sleep_hours'])}h</span>
  </div>
  <div class="pf-bar-track">
    <div class="pf-bar-fill-lime" style="width: {sleep_pct}%;"></div>
  </div>
</div>
<div class="pf-pill-metric" style="margin-bottom: 16px;">
  <div class="pf-pill-metric-label">Current Routine / Load</div>
  <div class="pf-pill-metric-val">{_esc(profile['routines'])}</div>
</div>
"""
                )
                if st.button("Generate Recovery Protocol", key="btn_recovery"):
                    with st.spinner("Generating Content..."):
                        prompt = build_recovery_prompt(profile)
                        st.session_state.ai_outputs["recovery"] = get_gemini_response(prompt)

        with col_rec:
            with st.container(key="panel_output_recovery"):
                st.html(
                    """
<div class="pf-tele-top" style="margin-bottom: 12px;">
  <span class="pf-tele-tag">PERSONALIZED RECOVERY BRIEF</span>
  <span class="pf-tele-badge">COACH MODE</span>
</div>
"""
                )
                recovery_out = st.session_state.ai_outputs.get("recovery")
                if recovery_out:
                    st.markdown(recovery_out)
                else:
                    render_empty_output(
                        badge="RECOVERY ENGINE READY",
                        title="Unlock Your Recovery Protocol",
                        copy="Generate tailored hydration, mobility, and sleep-optimization strategies matched to your current routine.",
                    )


def render_insights_section() -> None:
    with st.container(key="section_insights"):
        render_section_header(
            anchor_id="insights",
            step_label="MODULE 06 • KNOWLEDGE BASE",
            title="Pure Fit Health Insights",
            subtitle="Ask any training, nutrition, or physiology question for a clear science-grounded answer.",
            status_label="Mode",
            status_value="Evidence-Oriented Q&A",
            icon_name="lightbulb",
            centered=True,
            lime_badge=True,
        )

        st.html(
            f"""
<div style="max-width: 680px; margin: 0 auto 20px auto;">
  {infographic_science_graph(compact=False)}
</div>
"""
        )

        with st.container(key="panel_insights_query"):
            col_q, col_ask = st.columns([3.2, 1], gap="medium")
            with col_q:
                query = st.text_input(
                    "Ask a health question:",
                    placeholder="e.g., How much protein per meal maximizes muscle protein synthesis?",
                    key="health_insight_query",
                )
            with col_ask:
                st.html("<div style='height: 28px;'></div>")
                ask_clicked = st.button("Ask Expert", key="btn_ask_expert")

            if ask_clicked and query.strip():
                with st.spinner("Synthesizing research..."):
                    prompt = build_health_insight_prompt(query)
                    st.session_state.ai_outputs["insights_query"] = query
                    st.session_state.ai_outputs["insights"] = get_gemini_response(prompt)
            elif ask_clicked and not query.strip():
                st.warning("Enter a health or fitness question first.")

        with st.container(key="panel_output_insights"):
            last_q = st.session_state.ai_outputs.get("insights_query")
            insight_out = st.session_state.ai_outputs.get("insights")
            header_badge = f"QUERY: {last_q}" if last_q else "SCIENCE BRIEF"
            st.html(
                f"""
<div class="pf-tele-top" style="margin-bottom: 12px;">
  <span class="pf-tele-tag">{_esc(header_badge)}</span>
  <span class="pf-tele-badge">RESEARCH SYNTHESIS</span>
</div>
"""
            )
            if insight_out:
                st.markdown(insight_out)
            else:
                render_empty_output(
                    badge="ASK ANYTHING",
                    title="Science-Backed Answers on Demand",
                    copy="Ask about hypertrophy volume, creatine timing, sleep debt, micronutrients, or injury prevention above.",
                )
