def infographic_profile_hub(compact: bool = False) -> str:
    pad = "14px 16px" if compact else "18px 20px"
    return f"""
<div class="pf-infog-box" style="padding: {pad};">
  <div class="pf-infog-head">
    <span class="pf-infog-label">CALIBRATION HUB</span>
    <span class="pf-infog-pill-lime">4-WAY SYNC</span>
  </div>
  <div class="pf-hub-diagram">
    <div class="pf-hub-col">
      <div class="pf-hub-node violet">GOALS</div>
      <div class="pf-hub-node lime">ROUTINE</div>
    </div>
    <div class="pf-hub-connector"><span></span><span></span></div>
    <div class="pf-hub-core">
      <div class="pf-hub-core-title">ATHLETE</div>
      <div class="pf-hub-core-sub">SYNC</div>
    </div>
    <div class="pf-hub-connector"><span></span><span></span></div>
    <div class="pf-hub-col">
      <div class="pf-hub-node lime">DIET</div>
      <div class="pf-hub-node violet">SLEEP</div>
    </div>
  </div>
</div>
"""


def infographic_workout_split(compact: bool = False) -> str:
    pad = "14px 16px" if compact else "18px 20px"
    bar_h = "72px" if compact else "92px"
    bars = [
        ("MON", 70, "v"),
        ("TUE", 92, "l"),
        ("WED", 32, "m"),
        ("THU", 80, "v"),
        ("FRI", 98, "l"),
        ("SAT", 62, "v"),
        ("SUN", 26, "m"),
    ]
    bars_html = "".join(
        f'<div class="pf-bar-col">'
        f'<div class="pf-bar-slot" style="height: {bar_h};">'
        f'<div class="pf-bar-stick {tone}" style="height: {pct}%;"></div>'
        f'</div>'
        f'<span class="pf-bar-day {tone}">{day}</span>'
        f'</div>'
        for day, pct, tone in bars
    )
    return f"""
<div class="pf-infog-box" style="padding: {pad};">
  <div class="pf-infog-head">
    <span class="pf-infog-label">WEEKLY SPLIT VOLUME</span>
    <span class="pf-infog-pill-lime">1–7 DAY SPLIT</span>
  </div>
  <div class="pf-bars-grid">{bars_html}</div>
</div>
"""


def infographic_meal_matrix(compact: bool = False) -> str:
    pad = "14px 16px" if compact else "18px 20px"
    return f"""
<div class="pf-infog-box" style="padding: {pad};">
  <div class="pf-infog-head">
    <span class="pf-infog-label">MACRO DISTRIBUTION</span>
    <span class="pf-infog-pill-violet">7-DAY MENU</span>
  </div>
  <div class="pf-macro-wrap">
    <div class="pf-donut-ring">
      <div class="pf-donut-inner">
        <span class="pf-donut-big">7D</span>
        <span class="pf-donut-sub">MACROS</span>
      </div>
    </div>
    <div class="pf-macro-legend">
      <div class="pf-macro-row"><span class="pf-dot lime"></span><span>Protein • Muscle Repair</span></div>
      <div class="pf-macro-row"><span class="pf-dot violet"></span><span>Carbs • Training Fuel</span></div>
      <div class="pf-macro-row"><span class="pf-dot slate"></span><span>Fats • Hormonal Balance</span></div>
    </div>
  </div>
</div>
"""


def infographic_plate_scan(compact: bool = False) -> str:
    pad = "14px 16px" if compact else "18px 20px"
    return f"""
<div class="pf-infog-box" style="padding: {pad};">
  <div class="pf-infog-head">
    <span class="pf-infog-label">VISION PLATE RETICLE</span>
    <span class="pf-infog-pill-lime">AI SCAN</span>
  </div>
  <div class="pf-scan-wrap">
    <div class="pf-reticle">
      <span class="pf-corner tl"></span>
      <span class="pf-corner tr"></span>
      <span class="pf-corner bl"></span>
      <span class="pf-corner br"></span>
      <div class="pf-plate-circle">
        <span class="pf-food-blob b1"></span>
        <span class="pf-food-blob b2"></span>
        <span class="pf-food-blob b3"></span>
        <div class="pf-scan-beam"></div>
      </div>
    </div>
    <div class="pf-scan-chips">
      <div class="pf-scan-chip lime">KCAL ESTIMATE</div>
      <div class="pf-scan-chip-row">
        <div class="pf-scan-chip violet">PROTEIN</div>
        <div class="pf-scan-chip violet">CARBS</div>
      </div>
      <div class="pf-scan-chip">FATS &amp; PORTIONS</div>
    </div>
  </div>
</div>
"""


def infographic_recovery_wave(compact: bool = False) -> str:
    pad = "14px 16px" if compact else "18px 20px"
    stages = [
        ("LOAD", 38, "slate"),
        ("WIND DOWN", 56, "violet"),
        ("DEEP SLEEP", 82, "violet"),
        ("REM CYCLE", 74, "violet"),
        ("RESTORED", 96, "lime"),
    ]
    stage_html = "".join(
        f'<div class="pf-rec-step">'
        f'<div class="pf-rec-track"><div class="pf-rec-fill {tone}" style="height: {pct}%;"></div></div>'
        f'<span class="pf-rec-lbl {tone}">{lbl}</span>'
        f'</div>'
        for lbl, pct, tone in stages
    )
    return f"""
<div class="pf-infog-box" style="padding: {pad};">
  <div class="pf-infog-head">
    <span class="pf-infog-label">RECOVERY &amp; SLEEP PHASES</span>
    <span class="pf-infog-pill-lime">PEAK READINESS</span>
  </div>
  <div class="pf-rec-grid">{stage_html}</div>
</div>
"""


def infographic_science_graph(compact: bool = False) -> str:
    pad = "14px 16px" if compact else "18px 20px"
    return f"""
<div class="pf-infog-box" style="padding: {pad};">
  <div class="pf-infog-head">
    <span class="pf-infog-label">RESEARCH SYNTHESIS PIPELINE</span>
    <span class="pf-infog-pill-violet">SCIENCE Q&amp;A</span>
  </div>
  <div class="pf-graph-flow">
    <div class="pf-graph-node query">QUERY</div>
    <div class="pf-graph-arrow">→</div>
    <div class="pf-graph-pillars">
      <div class="pf-graph-pill">PHYSIOLOGY</div>
      <div class="pf-graph-pill lime">NUTRITION</div>
      <div class="pf-graph-pill">BIOMECHANICS</div>
    </div>
    <div class="pf-graph-arrow">→</div>
    <div class="pf-graph-node evidence">EVIDENCE</div>
  </div>
</div>
"""
