import json
import os
import re

import google.generativeai as genai
import streamlit as st
from dotenv import load_dotenv
from PIL import Image

# ---------------------------------------------------------------------------
# 0. Page config (must be the first Streamlit call)
# ---------------------------------------------------------------------------
st.set_page_config(page_title="Pure Fit", layout="wide", page_icon="🏋️‍♂️")

# ---------------------------------------------------------------------------
# 1. API key: .env / environment variable first, then st.secrets (safely)
# ---------------------------------------------------------------------------
load_dotenv()


def get_api_key():
    key = os.getenv("GOOGLE_API_KEY")
    if key:
        return key
    try:
        return st.secrets.get("GOOGLE_API_KEY")
    except Exception:
        # No secrets.toml present, or the key is missing
        return None


API_KEY = get_api_key()
if API_KEY:
    genai.configure(api_key=API_KEY)

MODEL_NAME = "gemini-2.5-flash"

# ---------------------------------------------------------------------------
# 2. Custom CSS (ReadyRX-inspired warm wellness aesthetic)
# ---------------------------------------------------------------------------
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --cream: #FAF6F2;
    --sand: #F3EAE2;
    --terracotta: #E69653;
    --terracotta-dark: #D4823C;
    --white: #FFFFFF;
    --charcoal: #1F1F1F;
    --muted: #6B625B;
    --border: #E8DDD4;
}

html, body, [class*="css"], .stApp, .stMarkdown, p, label, input, textarea, button {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    color: var(--charcoal);
}

/* Declutter default Streamlit chrome */
#MainMenu, footer { visibility: hidden; }
[data-testid="stHeader"] { background: transparent; }
[data-testid="stToolbar"] { display: none; }

.stApp { background-color: var(--cream); }
.block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1200px; }

h1, h2, h3, h4 { font-weight: 700; letter-spacing: -0.02em; color: var(--charcoal); }

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: var(--sand);
    border-right: 1px solid var(--border);
}
[data-testid="stSidebar"] [data-testid="stForm"] {
    background: var(--white);
}

/* Hero banner */
.hero {
    background: linear-gradient(135deg, #FFFFFF 0%, #F3EAE2 100%);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 2.2rem 2.4rem;
    margin-bottom: 1.5rem;
    box-shadow: 0 6px 24px rgba(230, 150, 83, 0.10);
}
.hero .pill {
    display: inline-block;
    background: var(--terracotta);
    color: #FFFFFF;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    padding: 0.3rem 0.9rem;
    border-radius: 9999px;
    margin-bottom: 0.9rem;
}
.hero h1 {
    font-size: 2.1rem;
    line-height: 1.2;
    margin: 0 0 0.5rem 0;
    padding: 0;
}
.hero h1 span { color: var(--terracotta); }
.hero p { color: var(--muted); font-size: 1.02rem; margin: 0; }

/* Forms & containers */
[data-testid="stForm"],
[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 20px;
}
[data-testid="stForm"] {
    border: 1px solid var(--border);
    background: var(--sand);
    padding: 1rem;
}

/* Inputs */
.stTextInput input, .stTextArea textarea, .stNumberInput input,
[data-baseweb="select"] > div {
    border-radius: 14px !important;
    border: 1px solid var(--border) !important;
    background-color: var(--white) !important;
}
.stTextInput input:focus, .stTextArea textarea:focus {
    border-color: var(--terracotta) !important;
    box-shadow: 0 0 0 1px var(--terracotta) !important;
}

/* Pill buttons */
.stButton > button,
.stDownloadButton > button,
[data-testid="stFormSubmitButton"] > button {
    background-color: var(--terracotta);
    color: #FFFFFF !important;
    border: none;
    border-radius: 9999px;
    padding: 0.6rem 1.6rem;
    font-weight: 600;
    transition: all 0.2s ease;
}
.stButton > button p,
.stDownloadButton > button p,
[data-testid="stFormSubmitButton"] > button p { color: #FFFFFF !important; }
.stButton > button:hover,
.stDownloadButton > button:hover,
[data-testid="stFormSubmitButton"] > button:hover {
    background-color: var(--terracotta-dark);
    color: #FFFFFF !important;
    box-shadow: 0 6px 16px rgba(230, 150, 83, 0.35);
    transform: translateY(-1px);
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 0.5rem;
    background: var(--sand);
    padding: 0.4rem;
    border-radius: 9999px;
    border: 1px solid var(--border);
}
.stTabs [data-baseweb="tab"] {
    border-radius: 9999px;
    padding: 0.55rem 1.3rem;
    font-weight: 600;
    background: transparent;
    color: var(--muted);
}
.stTabs [aria-selected="true"] {
    background: var(--terracotta) !important;
    color: #FFFFFF !important;
}
.stTabs [aria-selected="true"] p { color: #FFFFFF !important; }
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] { display: none; }

/* Metric + output cards */
.metric-card {
    background: var(--white);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 1.3rem 1rem;
    text-align: center;
    box-shadow: 0 4px 14px rgba(31, 31, 31, 0.04);
}
.metric-card .label {
    font-size: 0.78rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--muted);
}
.metric-card .value {
    font-size: 2rem;
    font-weight: 800;
    color: var(--terracotta);
    line-height: 1.2;
    margin-top: 0.3rem;
}
.metric-card .unit { font-size: 0.85rem; font-weight: 500; color: var(--muted); }

.dish-title { font-size: 1.5rem; font-weight: 800; margin: 0.8rem 0 1rem 0; }

.tip-card {
    background: var(--sand);
    border: 1px solid var(--border);
    border-left: 5px solid var(--terracotta);
    border-radius: 20px;
    padding: 1.1rem 1.4rem;
    margin-top: 1rem;
}
.tip-card .tip-label {
    font-weight: 700;
    color: var(--terracotta-dark);
    font-size: 0.8rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
}

.output-card {
    background: var(--white);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 1.4rem 1.6rem;
    margin-top: 1rem;
}

.section-note { color: var(--muted); font-size: 0.95rem; margin-bottom: 0.8rem; }

.disclaimer {
    text-align: center;
    color: #8A8179;
    font-size: 0.78rem;
    margin-top: 2.5rem;
    padding-top: 1rem;
    border-top: 1px solid var(--border);
}

[data-testid="stFileUploader"] section {
    border-radius: 20px;
    border: 1.5px dashed var(--terracotta);
    background: var(--white);
}
[data-testid="stImage"] img { border-radius: 20px; }
hr { border-color: var(--border); }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# 3. Session state
# ---------------------------------------------------------------------------
SLEEP_OPTIONS = ["<5", "6", "7", "8", "9+"]
STRESS_OPTIONS = ["Low", "Medium", "High"]

if "health_profile" not in st.session_state:
    st.session_state.health_profile = {
        "goals": "Lose 10 pounds and gain muscle",
        "conditions": "None",
        "routines": "Sedentary, 2 days of walking",
        "preferences": "High protein, Vegetarian",
        "restrictions": "No dairy",
        "sleep_hours": "7",
        "stress_level": "Medium",
        "budget": 150,
    }

# Make sure older/partial sessions always have every key
for _k, _v in {"stress_level": "Medium", "budget": 150}.items():
    st.session_state.health_profile.setdefault(_k, _v)

for _k in ("workout_plan", "meal_plan", "recovery_plan", "qa_answer", "macro_result"):
    st.session_state.setdefault(_k, None)

profile = st.session_state.health_profile


# ---------------------------------------------------------------------------
# 4. Core AI helpers
# ---------------------------------------------------------------------------
def get_gemini_response(prompt, image_data=None, json_mode=False):
    """Call Gemini. Returns text (or an error string beginning with the warning icon)."""
    if not API_KEY:
        return (
            "⚠️ API Error: GOOGLE_API_KEY not found. Add it to your .env file "
            "or to .streamlit/secrets.toml."
        )
    try:
        model = genai.GenerativeModel(MODEL_NAME)
        kwargs = {}
        if json_mode:
            kwargs["generation_config"] = {"response_mime_type": "application/json"}
        if image_data:
            response = model.generate_content([prompt, image_data[0]], **kwargs)
        else:
            response = model.generate_content(prompt, **kwargs)
        return response.text
    except Exception as e:
        return f"⚠️ API Error: {str(e)}. Please check your API key and internet connection."


def input_image_setup(uploaded_file):
    if uploaded_file is not None:
        return [{"mime_type": uploaded_file.type, "data": uploaded_file.getvalue()}]
    return None


def is_error(text):
    return isinstance(text, str) and text.startswith("⚠️")


def parse_macro_json(raw):
    """Parse the model's JSON, tolerating code fences or a wrapping list."""
    cleaned = re.sub(r"^```(?:json)?|```$", "", raw.strip(), flags=re.MULTILINE).strip()
    data = json.loads(cleaned)
    if isinstance(data, list):
        data = data[0] if data else {}
    return data


def profile_summary():
    p = st.session_state.health_profile
    return (
        f"Goals: {p['goals']}. Current routine: {p['routines']}. "
        f"Medical conditions: {p['conditions']}. Food preferences: {p['preferences']}. "
        f"Dietary restrictions: {p['restrictions']}. Average sleep: {p['sleep_hours']} hours. "
        f"Stress level: {p['stress_level']}. Daily food budget: ₹{p['budget']}."
    )


def metric_card(label, value, unit=""):
    return (
        f'<div class="metric-card"><div class="label">{label}</div>'
        f'<div class="value">{value}<span class="unit"> {unit}</span></div></div>'
    )


def fmt_num(value):
    try:
        num = float(value)
        return str(int(num)) if num == int(num) else f"{num:.1f}"
    except (TypeError, ValueError):
        return str(value) if value not in (None, "") else "—"


# ---------------------------------------------------------------------------
# 5. Sidebar: profile form
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("## 📋 Your Profile")
    st.caption("Update anytime — every plan uses these details.")
    with st.form("profile_form"):
        goals = st.text_area("Primary Goals", value=profile["goals"])
        routines = st.text_area("Current Routine/Level", value=profile["routines"])
        conditions = st.text_input("Medical Conditions", value=profile["conditions"])
        prefs = st.text_area("Food Preferences", value=profile["preferences"])
        restric = st.text_area("Dietary Restrictions", value=profile["restrictions"])
        budget = st.number_input(
            "Daily Food Budget (₹)",
            min_value=0,
            max_value=5000,
            step=10,
            value=int(profile["budget"]),
        )
        sleep = st.select_slider(
            "Avg Sleep Hours",
            options=SLEEP_OPTIONS,
            value=profile["sleep_hours"] if profile["sleep_hours"] in SLEEP_OPTIONS else "7",
        )
        stress = st.select_slider(
            "Stress Level",
            options=STRESS_OPTIONS,
            value=profile["stress_level"] if profile["stress_level"] in STRESS_OPTIONS else "Medium",
        )

        if st.form_submit_button("Update Pure Fit Profile", use_container_width=True):
            st.session_state.health_profile.update(
                {
                    "goals": goals,
                    "routines": routines,
                    "conditions": conditions,
                    "preferences": prefs,
                    "restrictions": restric,
                    "sleep_hours": sleep,
                    "stress_level": stress,
                    "budget": int(budget),
                }
            )
            st.success("Profile saved! Your plans will now be tailored.")

    if not API_KEY:
        st.warning("No GOOGLE_API_KEY found. Add it to `.env` or `.streamlit/secrets.toml`.")

# ---------------------------------------------------------------------------
# 6. Hero header
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <div class="pill">⚡ Pure Fit</div>
        <h1>Pure Fit: Your AI <span>Performance</span> &amp; Student Nutrition Coach</h1>
        <p>Personalised workouts, budget-friendly Indian meal plans and instant macro scans — all in one place.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

tab_workout, tab_meal, tab_vision, tab_recovery = st.tabs(
    [
        "💪 Workout Architect",
        "🥗 Student Meal Planner",
        "📸 Vision Macro Scanner",
        "🛌 Recovery & Ask Coach",
    ]
)

# ---------------------------------------------------------------------------
# TAB 1: Workout Architect
# ---------------------------------------------------------------------------
with tab_workout:
    st.subheader("🏋️‍♂️ AI Strength & Conditioning")
    st.markdown(
        '<div class="section-note">Pick your equipment and training days — your split is built around your profile.</div>',
        unsafe_allow_html=True,
    )
    col_w1, col_w2 = st.columns([1, 2], gap="large")
    with col_w1:
        equipment = st.multiselect(
            "Available Equipment",
            ["Full Gym", "Dumbbells", "Bodyweight", "Bands"],
            default=["Bodyweight"],
        )
        days = st.slider("Days per week", 1, 7, 3)
        gen_workout = st.button("Generate My Workout Plan", key="btn_workout")

    with col_w2:
        if gen_workout:
            with st.spinner("Building your split..."):
                equip_text = ", ".join(equipment) if equipment else "no equipment (bodyweight only)"
                prompt = (
                    "Trainer Mode: You are an expert strength & conditioning coach. "
                    f"Create a {days}-day per week workout split using: {equip_text}. "
                    f"Client profile: {profile_summary()} "
                    "Include warm-up, exercises with sets x reps, rest times, progression tips and "
                    "rest-day guidance. Respect any medical conditions and keep it beginner-appropriate "
                    "to the stated routine level."
                )
                result = get_gemini_response(prompt)
                st.session_state.workout_plan = None if is_error(result) else result
                if is_error(result):
                    st.error(result)

        if st.session_state.workout_plan:
            st.markdown('<div class="output-card">', unsafe_allow_html=True)
            st.markdown(st.session_state.workout_plan)
            st.markdown("</div>", unsafe_allow_html=True)
            st.download_button(
                "⬇️ Download Workout Split (.txt)",
                data=st.session_state.workout_plan,
                file_name="pure_fit_workout_plan.txt",
                mime="text/plain",
                key="dl_workout",
            )

# ---------------------------------------------------------------------------
# TAB 2: Student Meal Planner
# ---------------------------------------------------------------------------
with tab_meal:
    st.subheader("🥗 Student Meal Planner")
    st.markdown(
        f'<div class="section-note">A 7-day plan using budget-friendly Indian staples, '
        f'kept within your ₹{profile["budget"]}/day budget.</div>',
        unsafe_allow_html=True,
    )
    gen_meal = st.button("Generate Weekly Meal Plan", key="btn_meal")

    if gen_meal:
        with st.spinner("Optimizing macros and budget..."):
            prompt = (
                "Nutritionist Mode: Create a 7-day meal plan for an Indian college student. "
                f"Client profile: {profile_summary()} "
                "Build meals around affordable Indian student staples such as dal, paneer, soya chunks, "
                "oats, eggs, rice, roti, chana, seasonal vegetables and fruit — but strictly honour the "
                "food preferences and dietary restrictions (e.g. skip eggs if vegetarian-only, skip paneer "
                "if dairy-free, and substitute soya/tofu/legumes instead). "
                f"Keep the estimated cost of each day under ₹{profile['budget']}. "
                "For each day list breakfast, lunch, snack and dinner with approximate calories and "
                "protein, plus an estimated daily cost in ₹. Finish with a short budget grocery list "
                "and 3 meal-prep tips for a hostel or PG kitchen."
            )
            result = get_gemini_response(prompt)
            st.session_state.meal_plan = None if is_error(result) else result
            if is_error(result):
                st.error(result)

    if st.session_state.meal_plan:
        st.markdown('<div class="output-card">', unsafe_allow_html=True)
        st.markdown(st.session_state.meal_plan)
        st.markdown("</div>", unsafe_allow_html=True)
        st.download_button(
            "⬇️ Download Meal Plan (.txt)",
            data=st.session_state.meal_plan,
            file_name="pure_fit_meal_plan.txt",
            mime="text/plain",
            key="dl_meal",
        )

# ---------------------------------------------------------------------------
# TAB 3: Vision Macro Scanner
# ---------------------------------------------------------------------------
with tab_vision:
    st.subheader("📸 Vision Macro Scanner")
    st.markdown(
        '<div class="section-note">Snap or upload a photo of your meal for an instant macro estimate.</div>',
        unsafe_allow_html=True,
    )
    uploaded_file = st.file_uploader(
        "Upload a photo of your meal", type=["jpg", "jpeg", "png"], key="meal_photo"
    )

    if uploaded_file:
        img_col, res_col = st.columns([1, 1.4], gap="large")
        with img_col:
            st.image(Image.open(uploaded_file), use_container_width=True)
            analyze = st.button("Analyze Plate", key="btn_analyze")

        with res_col:
            if analyze:
                with st.spinner("Analyzing plate..."):
                    img_data = input_image_setup(uploaded_file)
                    prompt = (
                        "You are a sports nutritionist. Analyze this food image and estimate the "
                        "nutrition for the whole plate shown. Respond ONLY with a JSON object with "
                        'exactly these keys: "dish_name" (string), "calories" (number, kcal), '
                        '"protein_g" (number), "carbs_g" (number), "fats_g" (number), '
                        '"coach_tip" (string, one or two sentences of practical advice tailored to this '
                        f"client: {profile_summary()})"
                    )
                    raw = get_gemini_response(prompt, img_data, json_mode=True)
                    if is_error(raw):
                        st.session_state.macro_result = None
                        st.error(raw)
                    else:
                        try:
                            st.session_state.macro_result = parse_macro_json(raw)
                        except (json.JSONDecodeError, TypeError, ValueError):
                            st.session_state.macro_result = None
                            st.error("⚠️ Couldn't read the scan result. Please try again with a clearer photo.")

            result = st.session_state.macro_result
            if result:
                st.markdown(
                    f'<div class="dish-title">🍽️ {result.get("dish_name", "Your meal")}</div>',
                    unsafe_allow_html=True,
                )
                m1, m2, m3, m4 = st.columns(4)
                m1.markdown(metric_card("Calories", fmt_num(result.get("calories")), "kcal"), unsafe_allow_html=True)
                m2.markdown(metric_card("Protein", fmt_num(result.get("protein_g")), "g"), unsafe_allow_html=True)
                m3.markdown(metric_card("Carbs", fmt_num(result.get("carbs_g")), "g"), unsafe_allow_html=True)
                m4.markdown(metric_card("Fats", fmt_num(result.get("fats_g")), "g"), unsafe_allow_html=True)
                st.markdown(
                    f'<div class="tip-card"><div class="tip-label">💡 Coach Tip</div>'
                    f'{result.get("coach_tip", "Keep your plate balanced with protein, fibre and healthy fats.")}</div>',
                    unsafe_allow_html=True,
                )
    else:
        # Clear stale results when the photo is removed
        st.session_state.macro_result = None

# ---------------------------------------------------------------------------
# TAB 4: Recovery & Ask Coach
# ---------------------------------------------------------------------------
with tab_recovery:
    col_r, col_q = st.columns(2, gap="large")

    with col_r:
        st.subheader("🛌 Recovery Protocol")
        st.markdown(
            f'<div class="section-note">Based on your {profile["sleep_hours"]} hrs of sleep and '
            f'{profile["stress_level"].lower()} stress.</div>',
            unsafe_allow_html=True,
        )
        if st.button("Generate Recovery Protocol", key="btn_recovery"):
            with st.spinner("Generating recovery protocol..."):
                prompt = (
                    "Coach Mode: Suggest practical recovery tips for someone sleeping "
                    f"{profile['sleep_hours']} hours per night with a {profile['stress_level']} stress "
                    f"level and this routine: {profile['routines']}. "
                    f"Their goals: {profile['goals']}. Medical conditions: {profile['conditions']}. "
                    "Cover sleep hygiene, stress management, mobility/stretching, hydration and "
                    "student-friendly habits. Keep it concise and actionable."
                )
                result = get_gemini_response(prompt)
                st.session_state.recovery_plan = None if is_error(result) else result
                if is_error(result):
                    st.error(result)

        if st.session_state.recovery_plan:
            st.markdown('<div class="output-card">', unsafe_allow_html=True)
            st.markdown(st.session_state.recovery_plan)
            st.markdown("</div>", unsafe_allow_html=True)

    with col_q:
        st.subheader("💡 Ask the Coach")
        st.markdown(
            '<div class="section-note">Ask any fitness, nutrition or wellness question.</div>',
            unsafe_allow_html=True,
        )
        query = st.text_input(
            "Ask a health question:",
            placeholder="e.g. How much protein do I need to build muscle?",
            key="health_query",
        )
        if st.button("Ask Expert", key="btn_ask"):
            if not query.strip():
                st.warning("Please type a question first.")
            else:
                with st.spinner("Thinking..."):
                    result = get_gemini_response(
                        f"Answer using science, in clear and concise language. Client profile: "
                        f"{profile_summary()} Question: {query}"
                    )
                    st.session_state.qa_answer = None if is_error(result) else result
                    if is_error(result):
                        st.error(result)

        if st.session_state.qa_answer:
            st.markdown('<div class="output-card">', unsafe_allow_html=True)
            st.markdown(st.session_state.qa_answer)
            st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# 7. Disclaimer
# ---------------------------------------------------------------------------
st.markdown(
    '<div class="disclaimer">Pure Fit AI is an assistant, not a substitute for professional medical advice. '
    "Always consult a physician or qualified professional before starting a new exercise or nutrition program.</div>",
    unsafe_allow_html=True,
)
