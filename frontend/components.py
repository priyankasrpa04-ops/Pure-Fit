import html
from typing import Dict
import streamlit as st
import streamlit.components.v1 as components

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


def render_navbar() -> None:
    st.html(
        """
<div class="pf-nav-wrap">
  <nav class="pf-nav" aria-label="Primary Navigation">
    <a class="pf-brand" href="#hero">
      <div class="pf-brand-mark">
        <span class="material-symbols-rounded" style="color: #D9FF00; font-size: 20px;">bolt</span>
      </div>
      <div class="pf-brand-name">PURE<span>FIT</span></div>
    </a>
    <div class="pf-nav-links">
      <a class="pf-nav-link" href="#features">Modules</a>
      <a class="pf-nav-link" href="#assessment">Profile</a>
      <a class="pf-nav-link" href="#workout">Workout</a>
      <a class="pf-nav-link" href="#meal">Nutrition</a>
      <a class="pf-nav-link" href="#analysis">Food Scan</a>
      <a class="pf-nav-link" href="#recovery">Recovery</a>
      <a class="pf-nav-link" href="#insights">Insights</a>
    </div>
    <a class="pf-nav-cta" href="#assessment">Set Goals ↗</a>
  </nav>
</div>
"""
    )


def render_hero(profile: Dict[str, str]) -> None:
    goals = _esc(profile.get("goals", ""))
    sleep = _esc(profile.get("sleep_hours", "7"))
    prefs = _esc(profile.get("preferences", ""))
    routines = _esc(profile.get("routines", ""))

    sleep_map = {"<5": 52, "6": 72, "7": 84, "8": 96, "9+": 98}
    readiness = sleep_map.get(profile.get("sleep_hours", "7"), 84)

    st.html(
        f"""
<span id="hero" class="pf-anchor"></span>
<section class="pf-hero pf-reveal pf-reveal-css">
  <div class="pf-hero-grid">
    <div>
      <h1 class="pf-hero-title">
        TRAIN <span class="violet">SMARTER.</span><br>
        FUEL <span class="lime">PRECISION.</span>
      </h1>
      <p class="pf-hero-sub">
        Your intelligent fitness, nutrition, and recovery command center.
        Built to turn your daily routine, plate photos, and goals into tailored coaching in seconds.
      </p>
      <div class="pf-hero-actions">
        <a class="pf-btn-lime" href="#assessment">Configure Your Profile →</a>
        <a class="pf-btn-ghost" href="#features">Explore 6 Modules</a>
      </div>
      <div class="pf-hero-stats">
        <div>
          <div class="pf-stat-num">06<span>+</span></div>
          <div class="pf-stat-label">Coaching Modules</div>
        </div>
        <div>
          <div class="pf-stat-num">7<span>-DAY</span></div>
          <div class="pf-stat-label">Adaptive Splits &amp; Meals</div>
        </div>
        <div>
          <div class="pf-stat-num">VISION</div>
          <div class="pf-stat-label">Instant Plate Macros</div>
        </div>
      </div>
    </div>

    <div class="pf-telemetry-stack">
      <div class="pf-tele-card accent">
        <div class="pf-tele-top">
          <span class="pf-tele-tag">Active Athlete Objective</span>
          <span class="pf-tele-badge">LIVE SYNC</span>
        </div>
        <div class="pf-tele-value">{goals}</div>
        <div class="pf-bar-track">
          <div class="pf-bar-fill-violet" style="width: 78%;"></div>
        </div>
      </div>

      <div class="pf-tele-row">
        <div class="pf-tele-card">
          <div class="pf-tele-top">
            <span class="pf-tele-tag">Sleep Readiness</span>
          </div>
          <div class="pf-ring-row">
            <div class="pf-css-ring" style="background: conic-gradient(#D9FF00 0% {readiness}%, rgba(255,255,255,0.08) {readiness}% 100%);">
              <div class="pf-css-ring-inner">{sleep}h</div>
            </div>
            <div>
              <div class="pf-tele-value">{readiness}%</div>
              <div class="pf-tele-tag">Recovery Index</div>
            </div>
          </div>
        </div>

        <div class="pf-tele-card">
          <div class="pf-tele-top">
            <span class="pf-tele-tag">Nutrition Bias</span>
          </div>
          <div class="pf-tele-value" style="font-size: 0.96rem;">{prefs}</div>
          <div class="pf-bar-track">
            <div class="pf-bar-fill-lime" style="width: 86%;"></div>
          </div>
        </div>
      </div>

      <div class="pf-tele-card">
        <div class="pf-tele-top">
          <span class="pf-tele-tag">Current Baseline Routine</span>
          <span style="font-family: var(--font-mono); font-size: 0.72rem; color: #A78BFA;">PROFILE READY</span>
        </div>
        <div class="pf-tele-value" style="font-size: 0.94rem; color: #CBD5E1;">{routines}</div>
      </div>
    </div>
  </div>
</section>
"""
    )


def render_feature_showcase() -> None:
    st.html(
        f"""
<span id="features" class="pf-anchor"></span>
<section class="pf-showcase-band pf-reveal pf-reveal-css">
  <div class="pf-section-intro">
    <div>
      <div class="pf-kicker">PERFORMANCE SUITE</div>
      <h2 class="pf-display-h2">Six Specialized Engines.<br>Visualized At A Glance.</h2>
    </div>
    <p class="pf-section-desc">
      Each module below operates as an independent workspace synced to your calibrated athlete profile.
    </p>
  </div>

  <div class="pf-bento">
    <a class="pf-bento-card pf-span-5" href="#assessment">
      <div>
        <div class="pf-bento-head">
          <div class="pf-icon-pill" style="color: #A78BFA;">
            <span class="material-symbols-rounded">target</span>
          </div>
          <span class="pf-bento-num">MODULE 01 • CALIBRATION</span>
        </div>
        <h3 class="pf-bento-title">Goal &amp; Lifestyle Profile</h3>
        <p class="pf-bento-copy">
          Calibrate fitness targets, routine baseline, food preferences, restrictions, and sleep metrics once to power every module.
        </p>
      </div>
      <div class="pf-bento-infographic">{infographic_profile_hub(compact=True)}</div>
      <span class="pf-bento-link">Calibrate Profile →</span>
    </a>

    <a class="pf-bento-card featured-violet pf-span-7" href="#workout">
      <div>
        <div class="pf-bento-head">
          <div class="pf-icon-pill">
            <span class="material-symbols-rounded">fitness_center</span>
          </div>
          <span class="pf-bento-num">MODULE 02 • STRENGTH</span>
        </div>
        <h3 class="pf-bento-title">AI Workout Architect</h3>
        <p class="pf-bento-copy">
          Build custom 1-to-7 day training splits tailored to your exact goal and available gear—from full commercial gyms to minimal bodyweight sessions.
        </p>
      </div>
      <div class="pf-bento-infographic">{infographic_workout_split(compact=True)}</div>
      <span class="pf-bento-link">Build Training Split →</span>
    </a>

    <a class="pf-bento-card pf-span-4" href="#meal">
      <div>
        <div class="pf-bento-head">
          <div class="pf-icon-pill">
            <span class="material-symbols-rounded">restaurant</span>
          </div>
          <span class="pf-bento-num">MODULE 03 • NUTRITION</span>
        </div>
        <h3 class="pf-bento-title">Precision Meal Matrix</h3>
        <p class="pf-bento-copy">
          Generate complete 7-day meal blueprints aligned with your macro preferences and dietary restrictions.
        </p>
      </div>
      <div class="pf-bento-infographic">{infographic_meal_matrix(compact=True)}</div>
      <span class="pf-bento-link">Generate 7-Day Plan →</span>
    </a>

    <a class="pf-bento-card featured-lime pf-span-4" href="#analysis">
      <div>
        <div class="pf-bento-head">
          <div class="pf-icon-pill">
            <span class="material-symbols-rounded">photo_camera</span>
          </div>
          <span class="pf-bento-num">MODULE 04 • VISION SCAN</span>
        </div>
        <h3 class="pf-bento-title">Food Plate Macro Scan</h3>
        <p class="pf-bento-copy">
          Upload a meal photo for instant multimodal calorie and macronutrient estimation.
        </p>
      </div>
      <div class="pf-bento-infographic">{infographic_plate_scan(compact=True)}</div>
      <span class="pf-bento-link">Analyze A Meal →</span>
    </a>

    <a class="pf-bento-card pf-span-4" href="#recovery">
      <div>
        <div class="pf-bento-head">
          <div class="pf-icon-pill" style="color: #A78BFA;">
            <span class="material-symbols-rounded">bedtime</span>
          </div>
          <span class="pf-bento-num">MODULE 05 • RECOVERY</span>
        </div>
        <h3 class="pf-bento-title">Recovery Protocol</h3>
        <p class="pf-bento-copy">
          Optimize sleep quality, soreness management, and daily readiness around your training load and schedule.
        </p>
      </div>
      <div class="pf-bento-infographic">{infographic_recovery_wave(compact=True)}</div>
      <span class="pf-bento-link">Optimize Recovery →</span>
    </a>

    <a class="pf-bento-card pf-span-12" href="#insights">
      <div class="pf-bento-wide-row">
        <div>
          <div class="pf-bento-head" style="margin-bottom: 10px; justify-content: flex-start; gap: 14px;">
            <div class="pf-icon-pill">
              <span class="material-symbols-rounded">lightbulb</span>
            </div>
            <span class="pf-bento-num">MODULE 06 • KNOWLEDGE BASE</span>
          </div>
          <h3 class="pf-bento-title">Science-Backed Health Insights</h3>
          <p class="pf-bento-copy" style="margin-bottom: 16px;">
            Ask physiology, supplementation, training frequency, or nutrition questions and receive clear, evidence-oriented explanations.
          </p>
          <span class="pf-bento-link">Ask Science Expert →</span>
        </div>
        <div class="pf-bento-infographic">{infographic_science_graph(compact=True)}</div>
      </div>
    </a>
  </div>
</section>
"""
    )


def render_section_header(
    anchor_id: str,
    step_label: str,
    title: str,
    subtitle: str,
    status_label: str,
    status_value: str,
    icon_name: str = "bolt",
    centered: bool = False,
    lime_badge: bool = False,
) -> None:
    header_cls = "pf-tool-header centered pf-reveal pf-reveal-css" if centered else "pf-tool-header pf-reveal pf-reveal-css"
    badge_cls = "pf-step-badge lime" if lime_badge else "pf-step-badge"
    icon_color = "#D9FF00" if lime_badge else "#A78BFA"
    st.html(
        f"""
<span id="{_esc(anchor_id)}" class="pf-anchor"></span>
<div class="{header_cls}">
  <div>
    <div class="pf-tool-meta" style="{'justify-content: center;' if centered else ''}">
      <div class="pf-icon-pill" style="width: 36px; height: 36px; border-radius: 11px; color: {icon_color};">
        <span class="material-symbols-rounded" style="font-size: 19px;">{_esc(icon_name)}</span>
      </div>
      <span class="{badge_cls}">{_esc(step_label)}</span>
    </div>
    <h2 class="pf-tool-title">{_esc(title)}</h2>
    <p class="pf-tool-sub" style="{'margin: 8px auto 0 auto;' if centered else ''}">{_esc(subtitle)}</p>
  </div>
  <div class="pf-status-chip">{_esc(status_label)}: <b>{_esc(status_value)}</b></div>
</div>
"""
    )


def render_empty_output(badge: str, title: str, copy: str) -> None:
    st.html(
        f"""
<div class="pf-empty-state">
  <span class="pf-empty-badge">{_esc(badge)}</span>
  <h4 class="pf-empty-title">{_esc(title)}</h4>
  <p class="pf-empty-copy">{_esc(copy)}</p>
</div>
"""
    )


def render_footer(api_ready: bool) -> None:
    engine_status = "SYSTEM READY" if api_ready else "API KEY MISSING"
    dot_color = "#D9FF00" if api_ready else "#F87171"

    st.html(
        f"""
<footer class="pf-footer pf-reveal pf-reveal-css">
  <div style="display: flex; align-items: center; gap: 12px;">
    <div class="pf-brand-name">PURE<span>FIT</span></div>
    <span style="font-family: var(--font-mono); font-size: 0.72rem; color: #9CA3AF; display: inline-flex; align-items: center; gap: 6px; padding: 5px 11px; border-radius: 999px; background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.08);">
      <span style="width: 7px; height: 7px; border-radius: 50%; background: {dot_color};"></span>
      {engine_status}
    </span>
  </div>
  <p class="pf-footer-note">
    Pure Fit AI is an assistant. Always consult a physician before starting new training or nutrition programs.
  </p>
</footer>
"""
    )


def inject_scroll_animations() -> None:
    components.html(
        """
<script>
(function() {
  try {
    const doc = window.parent.document;
    doc.documentElement.classList.add('pf-anim-ready');
    const targets = doc.querySelectorAll('.pf-reveal');
    if (!('IntersectionObserver' in window.parent)) {
      targets.forEach(el => el.classList.add('is-visible'));
      return;
    }
    const observer = new window.parent.IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
        }
      });
    }, { threshold: 0.08, rootMargin: '0px 0px -30px 0px' });

    targets.forEach((el) => {
      const rect = el.getBoundingClientRect();
      if (rect.top < window.parent.innerHeight) {
        el.classList.add('is-visible');
      }
      observer.observe(el);
    });
  } catch (e) {
  }
})();
</script>
""",
        height=0,
    )
