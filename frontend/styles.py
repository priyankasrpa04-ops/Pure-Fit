import streamlit as st

GLOBAL_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700&family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@24,500,0,0&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@600;700&family=Syne:wght@700;800&display=swap');

.material-symbols-rounded {
    font-family: 'Material Symbols Rounded' !important;
    font-weight: normal;
    font-style: normal;
    font-size: 21px;
    line-height: 1;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    user-select: none;
}

:root {
    --bg-void: #050508;
    --bg-charcoal: #0B0C10;
    --bg-surface: #12141C;
    --bg-surface-2: #181B26;
    --bg-glass: rgba(14, 16, 23, 0.72);
    --accent-violet: #8B5CF6;
    --accent-violet-deep: #6D28D9;
    --accent-violet-soft: rgba(139, 92, 246, 0.16);
    --accent-lime: #D9FF00;
    --accent-lime-soft: rgba(217, 255, 0, 0.14);
    --text-primary: #F8FAFC;
    --text-secondary: #A1A8B8;
    --text-muted: #666E80;
    --border-subtle: rgba(255, 255, 255, 0.08);
    --border-strong: rgba(255, 255, 255, 0.16);
    --border-violet: rgba(139, 92, 246, 0.45);
    --border-lime: rgba(217, 255, 0, 0.4);
    --radius-xl: 30px;
    --radius-lg: 22px;
    --radius-md: 16px;
    --radius-pill: 999px;
    --font-display: 'Syne', 'Space Grotesk', sans-serif;
    --font-heading: 'Space Grotesk', sans-serif;
    --font-body: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    --font-mono: 'JetBrains Mono', monospace;
}

html {
    scroll-behavior: smooth !important;
    background-color: var(--bg-void) !important;
}

body,
[data-testid="stAppViewContainer"],
[data-testid="stApp"] {
    background-color: var(--bg-void) !important;
    background-image:
        radial-gradient(ellipse 65% 45% at 15% 0%, rgba(139, 92, 246, 0.15), transparent 60%),
        radial-gradient(ellipse 50% 40% at 88% 8%, rgba(217, 255, 0, 0.06), transparent 55%) !important;
    color: var(--text-primary) !important;
    font-family: var(--font-body) !important;
}

[data-testid="stHeader"],
[data-testid="stToolbar"],
#MainMenu,
footer {
    visibility: hidden !important;
    height: 0 !important;
    display: none !important;
}

[data-testid="stMainBlockContainer"],
.block-container {
    max-width: 1260px !important;
    padding: 96px 24px 72px 24px !important;
    margin: 0 auto !important;
}

.pf-anchor {
    display: block;
    position: relative;
    top: -102px;
    visibility: hidden;
    height: 0;
}

.pf-nav-wrap {
    position: fixed;
    top: 14px;
    left: 50%;
    transform: translateX(-50%);
    width: calc(100% - 32px);
    max-width: 1220px;
    z-index: 99999;
    pointer-events: auto;
}

.pf-nav {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    padding: 10px 14px 10px 20px;
    border-radius: var(--radius-pill);
    background: rgba(11, 12, 16, 0.78);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid rgba(255, 255, 255, 0.10);
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.06);
}

.pf-brand {
    display: flex;
    align-items: center;
    gap: 10px;
    text-decoration: none !important;
    color: var(--text-primary) !important;
    flex-shrink: 0;
}

.pf-brand-mark {
    width: 34px;
    height: 34px;
    border-radius: 11px;
    background: linear-gradient(135deg, var(--accent-violet) 0%, #5B21B6 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 0 20px rgba(139, 92, 246, 0.5);
    border: 1px solid rgba(255, 255, 255, 0.18);
}

.pf-brand-name {
    font-family: var(--font-display);
    font-weight: 800;
    font-size: 1.05rem;
    letter-spacing: -0.02em;
    color: var(--text-primary);
}

.pf-brand-name span {
    color: var(--accent-lime);
}

.pf-nav-links {
    display: flex;
    align-items: center;
    gap: 4px;
    overflow-x: auto;
    scrollbar-width: none;
}

.pf-nav-links::-webkit-scrollbar {
    display: none;
}

.pf-nav-link {
    text-decoration: none !important;
    color: var(--text-secondary) !important;
    font-family: var(--font-body);
    font-size: 0.84rem;
    font-weight: 600;
    padding: 7px 13px;
    border-radius: var(--radius-pill);
    white-space: nowrap;
    transition: all 0.22s ease;
}

.pf-nav-link:hover {
    color: var(--text-primary) !important;
    background: rgba(255, 255, 255, 0.07);
}

.pf-nav-cta {
    text-decoration: none !important;
    background: var(--accent-lime);
    color: #07080B !important;
    font-family: var(--font-heading);
    font-weight: 700;
    font-size: 0.82rem;
    padding: 9px 18px;
    border-radius: var(--radius-pill);
    white-space: nowrap;
    flex-shrink: 0;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    box-shadow: 0 0 24px rgba(217, 255, 0, 0.22);
}

.pf-nav-cta:hover {
    transform: translateY(-1px);
    box-shadow: 0 0 32px rgba(217, 255, 0, 0.42);
}

.pf-hero {
    position: relative;
    border-radius: var(--radius-xl);
    background: linear-gradient(155deg, #11131C 0%, #090A0E 65%, #120E20 100%);
    border: 1px solid var(--border-subtle);
    padding: 54px 46px;
    overflow: hidden;
    margin-bottom: 64px;
    box-shadow: 0 30px 90px rgba(0, 0, 0, 0.65);
}

.pf-hero::before {
    content: "";
    position: absolute;
    top: -120px;
    right: -90px;
    width: 420px;
    height: 420px;
    background: radial-gradient(circle, rgba(139, 92, 246, 0.28) 0%, transparent 70%);
    pointer-events: none;
}

.pf-hero::after {
    content: "";
    position: absolute;
    bottom: -140px;
    left: 28%;
    width: 360px;
    height: 360px;
    background: radial-gradient(circle, rgba(217, 255, 0, 0.09) 0%, transparent 70%);
    pointer-events: none;
}

.pf-hero-grid {
    position: relative;
    z-index: 2;
    display: grid;
    grid-template-columns: 1.25fr 0.95fr;
    gap: 40px;
    align-items: center;
}

.pf-hero-title {
    font-family: var(--font-display);
    font-weight: 800;
    font-size: clamp(2.6rem, 5.4vw, 4.9rem);
    line-height: 0.96;
    letter-spacing: -0.04em;
    color: var(--text-primary);
    margin: 0 0 22px 0;
}

.pf-hero-title .violet {
    background: linear-gradient(120deg, #A78BFA 0%, #8B5CF6 60%, #C084FC 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.pf-hero-title .lime {
    color: var(--accent-lime);
}

.pf-hero-sub {
    font-size: 1.05rem;
    line-height: 1.65;
    color: var(--text-secondary);
    max-width: 560px;
    margin: 0 0 30px 0;
}

.pf-hero-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 14px;
    margin-bottom: 34px;
}

.pf-btn-lime {
    display: inline-flex;
    align-items: center;
    gap: 9px;
    text-decoration: none !important;
    background: var(--accent-lime);
    color: #06070A !important;
    font-family: var(--font-heading);
    font-weight: 700;
    font-size: 0.95rem;
    padding: 14px 26px;
    border-radius: var(--radius-pill);
    transition: all 0.24s ease;
    box-shadow: 0 10px 30px rgba(217, 255, 0, 0.22);
}

.pf-btn-lime:hover {
    transform: translateY(-2px);
    box-shadow: 0 14px 36px rgba(217, 255, 0, 0.36);
}

.pf-btn-ghost {
    display: inline-flex;
    align-items: center;
    gap: 9px;
    text-decoration: none !important;
    background: rgba(255, 255, 255, 0.04);
    color: var(--text-primary) !important;
    font-family: var(--font-heading);
    font-weight: 600;
    font-size: 0.95rem;
    padding: 14px 24px;
    border-radius: var(--radius-pill);
    border: 1px solid rgba(255, 255, 255, 0.14);
    transition: all 0.24s ease;
}

.pf-btn-ghost:hover {
    background: rgba(139, 92, 246, 0.16);
    border-color: var(--border-violet);
    transform: translateY(-2px);
}

.pf-hero-stats {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 14px;
    padding-top: 22px;
    border-top: 1px solid var(--border-subtle);
}

.pf-stat-num {
    font-family: var(--font-display);
    font-size: 1.55rem;
    font-weight: 800;
    color: var(--text-primary);
    line-height: 1.1;
}

.pf-stat-num span {
    color: var(--accent-lime);
}

.pf-stat-label {
    font-size: 0.78rem;
    color: var(--text-muted);
    margin-top: 4px;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    font-family: var(--font-mono);
}

.pf-telemetry-stack {
    display: flex;
    flex-direction: column;
    gap: 14px;
}

.pf-tele-card {
    background: rgba(20, 22, 31, 0.85);
    border: 1px solid rgba(255, 255, 255, 0.10);
    border-radius: var(--radius-lg);
    padding: 20px 22px;
    backdrop-filter: blur(12px);
    box-shadow: 0 14px 34px rgba(0, 0, 0, 0.4);
    transition: transform 0.28s ease, border-color 0.28s ease;
}

.pf-tele-card:hover {
    transform: translateY(-3px);
    border-color: var(--border-violet);
}

.pf-tele-card.accent {
    background: linear-gradient(135deg, rgba(139, 92, 246, 0.22) 0%, rgba(20, 22, 31, 0.92) 70%);
    border-color: rgba(139, 92, 246, 0.35);
}

.pf-tele-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 10px;
}

.pf-tele-tag {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--text-secondary);
}

.pf-tele-badge {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: var(--radius-pill);
    background: var(--accent-lime-soft);
    color: var(--accent-lime);
    border: 1px solid var(--border-lime);
}

.pf-tele-value {
    font-family: var(--font-heading);
    font-weight: 700;
    font-size: 1.05rem;
    color: var(--text-primary);
    line-height: 1.4;
}

.pf-tele-row {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 14px;
}

.pf-ring-row {
    display: flex;
    align-items: center;
    gap: 14px;
}

.pf-css-ring {
    width: 62px;
    height: 62px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    box-shadow: 0 0 20px rgba(217, 255, 0, 0.16);
}

.pf-css-ring-inner {
    width: 48px;
    height: 48px;
    border-radius: 50%;
    background: #14161F;
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: var(--font-mono);
    font-size: 0.78rem;
    font-weight: 700;
    color: var(--text-primary);
}

.pf-infog-box {
    background: #0A0C12;
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 16px;
}

.pf-infog-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    margin-bottom: 12px;
}

.pf-infog-label {
    font-family: var(--font-mono);
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    color: var(--text-muted);
}

.pf-infog-pill-lime {
    font-family: var(--font-mono);
    font-size: 0.66rem;
    font-weight: 700;
    padding: 3px 9px;
    border-radius: 999px;
    color: var(--accent-lime);
    background: rgba(217, 255, 0, 0.12);
    border: 1px solid rgba(217, 255, 0, 0.34);
}

.pf-infog-pill-violet {
    font-family: var(--font-mono);
    font-size: 0.66rem;
    font-weight: 700;
    padding: 3px 9px;
    border-radius: 999px;
    color: #C4B5FD;
    background: rgba(139, 92, 246, 0.14);
    border: 1px solid rgba(139, 92, 246, 0.38);
}

.pf-hub-diagram {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
}

.pf-hub-col {
    display: flex;
    flex-direction: column;
    gap: 10px;
    flex: 1;
}

.pf-hub-node {
    font-family: var(--font-mono);
    font-size: 0.68rem;
    font-weight: 700;
    text-align: center;
    padding: 7px 8px;
    border-radius: 999px;
    background: #141724;
}

.pf-hub-node.violet {
    color: #E2E8F0;
    border: 1px solid rgba(139, 92, 246, 0.45);
}

.pf-hub-node.lime {
    color: var(--accent-lime);
    border: 1px solid rgba(217, 255, 0, 0.42);
}

.pf-hub-connector {
    display: flex;
    flex-direction: column;
    gap: 20px;
    width: 18px;
}

.pf-hub-connector span {
    display: block;
    height: 1.5px;
    background: linear-gradient(90deg, rgba(139, 92, 246, 0.65), rgba(217, 255, 0, 0.65));
}

.pf-hub-core {
    width: 66px;
    height: 66px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(139, 92, 246, 0.25) 0%, #151824 72%);
    border: 2px solid var(--accent-lime);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    box-shadow: 0 0 22px rgba(139, 92, 246, 0.35);
}

.pf-hub-core-title {
    font-family: var(--font-heading);
    font-size: 0.62rem;
    font-weight: 700;
    color: var(--text-primary);
}

.pf-hub-core-sub {
    font-family: var(--font-mono);
    font-size: 0.6rem;
    font-weight: 700;
    color: var(--accent-lime);
}

.pf-bars-grid {
    display: grid;
    grid-template-columns: repeat(7, minmax(0, 1fr));
    gap: 8px;
    align-items: end;
}

.pf-bar-col {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 6px;
}

.pf-bar-slot {
    width: 100%;
    display: flex;
    align-items: flex-end;
    justify-content: center;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    padding-bottom: 4px;
}

.pf-bar-stick {
    width: 62%;
    min-width: 12px;
    max-width: 24px;
    border-radius: 6px;
}

.pf-bar-stick.v { background: linear-gradient(180deg, #A78BFA, #7C3AED); }
.pf-bar-stick.l { background: linear-gradient(180deg, #E5FF4D, #D9FF00); box-shadow: 0 0 12px rgba(217, 255, 0, 0.28); }
.pf-bar-stick.m { background: #262A3A; }

.pf-bar-day {
    font-family: var(--font-mono);
    font-size: 0.64rem;
    font-weight: 700;
}

.pf-bar-day.v { color: #A1A8B8; }
.pf-bar-day.l { color: var(--accent-lime); }
.pf-bar-day.m { color: #52596B; }

.pf-macro-wrap {
    display: flex;
    align-items: center;
    gap: 16px;
}

.pf-donut-ring {
    width: 82px;
    height: 82px;
    border-radius: 50%;
    background: conic-gradient(#D9FF00 0deg 145deg, #8B5CF6 145deg 275deg, #475569 275deg 360deg);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.pf-donut-inner {
    width: 58px;
    height: 58px;
    border-radius: 50%;
    background: #0A0C12;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
}

.pf-donut-big {
    font-family: var(--font-heading);
    font-size: 0.86rem;
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1;
}

.pf-donut-sub {
    font-family: var(--font-mono);
    font-size: 0.56rem;
    font-weight: 700;
    color: var(--accent-lime);
}

.pf-macro-legend {
    display: flex;
    flex-direction: column;
    gap: 7px;
    flex: 1;
}

.pf-macro-row {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 0.76rem;
    font-weight: 600;
    color: #E2E8F0;
    background: #141724;
    padding: 5px 10px;
    border-radius: 8px;
}

.pf-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    flex-shrink: 0;
}

.pf-dot.lime { background: var(--accent-lime); }
.pf-dot.violet { background: var(--accent-violet); }
.pf-dot.slate { background: #64748B; }

.pf-scan-wrap {
    display: flex;
    align-items: center;
    gap: 14px;
}

.pf-reticle {
    position: relative;
    width: 88px;
    height: 88px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.pf-corner {
    position: absolute;
    width: 14px;
    height: 14px;
    border-color: var(--accent-lime);
    border-style: solid;
}

.pf-corner.tl { top: 0; left: 0; border-width: 2.5px 0 0 2.5px; border-radius: 4px 0 0 0; }
.pf-corner.tr { top: 0; right: 0; border-width: 2.5px 2.5px 0 0; border-radius: 0 4px 0 0; }
.pf-corner.bl { bottom: 0; left: 0; border-width: 0 0 2.5px 2.5px; border-radius: 0 0 0 4px; }
.pf-corner.br { bottom: 0; right: 0; border-width: 0 2.5px 2.5px 0; border-radius: 0 0 4px 0; }

.pf-plate-circle {
    position: relative;
    width: 64px;
    height: 64px;
    border-radius: 50%;
    background: #141724;
    border: 1.5px solid rgba(255, 255, 255, 0.16);
    overflow: hidden;
}

.pf-food-blob {
    position: absolute;
    border-radius: 50%;
}

.pf-food-blob.b1 { width: 20px; height: 20px; top: 14px; left: 12px; background: rgba(139, 92, 246, 0.65); }
.pf-food-blob.b2 { width: 16px; height: 16px; top: 20px; right: 12px; background: rgba(217, 255, 0, 0.55); }
.pf-food-blob.b3 { width: 14px; height: 14px; bottom: 12px; left: 24px; background: rgba(167, 139, 250, 0.5); }

.pf-scan-beam {
    position: absolute;
    left: 4px;
    right: 4px;
    top: 50%;
    height: 2px;
    background: var(--accent-lime);
    box-shadow: 0 0 10px var(--accent-lime);
}

.pf-scan-chips {
    display: flex;
    flex-direction: column;
    gap: 6px;
    flex: 1;
}

.pf-scan-chip-row {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 6px;
}

.pf-scan-chip {
    font-family: var(--font-mono);
    font-size: 0.66rem;
    font-weight: 700;
    text-align: center;
    padding: 6px 8px;
    border-radius: 9px;
    background: #141724;
    border: 1px solid rgba(255, 255, 255, 0.10);
    color: #A1A8B8;
}

.pf-scan-chip.lime {
    color: var(--accent-lime);
    border-color: rgba(217, 255, 0, 0.38);
}

.pf-scan-chip.violet {
    color: #E2E8F0;
    border-color: rgba(139, 92, 246, 0.42);
}

.pf-rec-grid {
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: 8px;
    align-items: end;
}

.pf-rec-step {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 6px;
}

.pf-rec-track {
    width: 100%;
    height: 68px;
    border-radius: 10px;
    background: #141724;
    display: flex;
    align-items: flex-end;
    padding: 4px;
}

.pf-rec-fill {
    width: 100%;
    border-radius: 7px;
}

.pf-rec-fill.slate { background: #334155; }
.pf-rec-fill.violet { background: linear-gradient(180deg, #A78BFA, #6D28D9); }
.pf-rec-fill.lime { background: linear-gradient(180deg, #E5FF4D, #D9FF00); box-shadow: 0 0 14px rgba(217, 255, 0, 0.3); }

.pf-rec-lbl {
    font-family: var(--font-mono);
    font-size: 0.58rem;
    font-weight: 700;
    text-align: center;
}

.pf-rec-lbl.slate { color: #64748B; }
.pf-rec-lbl.violet { color: #A1A8B8; }
.pf-rec-lbl.lime { color: var(--accent-lime); }

.pf-graph-flow {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
}

.pf-graph-node {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    font-weight: 700;
    padding: 12px 14px;
    border-radius: 12px;
    text-align: center;
    flex-shrink: 0;
}

.pf-graph-node.query {
    background: #161926;
    color: var(--text-primary);
    border: 1.5px solid var(--accent-violet);
}

.pf-graph-node.evidence {
    background: var(--accent-lime);
    color: #07080B;
}

.pf-graph-arrow {
    font-family: var(--font-mono);
    color: var(--accent-violet);
    font-weight: 700;
    font-size: 1rem;
}

.pf-graph-pillars {
    display: flex;
    flex-direction: column;
    gap: 5px;
    flex: 1;
}

.pf-graph-pill {
    font-family: var(--font-mono);
    font-size: 0.64rem;
    font-weight: 700;
    text-align: center;
    padding: 5px 8px;
    border-radius: 8px;
    background: #141724;
    border: 1px solid rgba(255, 255, 255, 0.12);
    color: #C4B5FD;
}

.pf-graph-pill.lime {
    color: var(--accent-lime);
    border-color: rgba(217, 255, 0, 0.38);
}

.pf-bar-track {
    width: 100%;
    height: 7px;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.07);
    overflow: hidden;
    margin-top: 10px;
}

.pf-bar-fill-violet {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, var(--accent-violet), #C084FC);
}

.pf-bar-fill-lime {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #A3E635, var(--accent-lime));
}

.pf-showcase-band {
    padding: 36px 32px;
    border-radius: var(--radius-xl);
    background: #08090D;
    border: 1px solid rgba(255, 255, 255, 0.07);
    margin-bottom: 68px;
}

.pf-section-intro {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    gap: 24px;
    margin: 0 0 26px 0;
    flex-wrap: wrap;
}

.pf-kicker {
    font-family: var(--font-mono);
    font-size: 0.76rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--accent-lime);
    margin-bottom: 8px;
}

.pf-display-h2 {
    font-family: var(--font-display);
    font-weight: 800;
    font-size: clamp(1.85rem, 3.6vw, 3rem);
    letter-spacing: -0.03em;
    line-height: 1.05;
    color: var(--text-primary);
    margin: 0;
}

.pf-section-desc {
    color: var(--text-secondary);
    font-size: 0.98rem;
    max-width: 440px;
    line-height: 1.6;
    margin: 0;
}

.pf-bento {
    display: grid;
    grid-template-columns: repeat(12, minmax(0, 1fr));
    gap: 18px;
}

.pf-bento-card {
    position: relative;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 16px;
    padding: 24px;
    border-radius: var(--radius-lg);
    background: linear-gradient(165deg, #141722 0%, #0D0F15 100%);
    border: 1px solid var(--border-subtle);
    text-decoration: none !important;
    overflow: hidden;
    transition: transform 0.28s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.28s ease, box-shadow 0.28s ease;
}

.pf-bento-card:hover {
    transform: translateY(-4px);
    border-color: var(--border-violet);
    box-shadow: 0 22px 45px rgba(0, 0, 0, 0.55), 0 0 32px rgba(139, 92, 246, 0.14);
}

.pf-bento-card.featured-violet {
    background: linear-gradient(145deg, rgba(139, 92, 246, 0.20) 0%, #10121A 68%);
    border-color: rgba(139, 92, 246, 0.34);
}

.pf-bento-card.featured-lime {
    background: linear-gradient(145deg, rgba(217, 255, 0, 0.10) 0%, #10121A 65%);
    border-color: rgba(217, 255, 0, 0.26);
}

.pf-span-7 { grid-column: span 7; }
.pf-span-5 { grid-column: span 5; }
.pf-span-4 { grid-column: span 4; }
.pf-span-6 { grid-column: span 6; }
.pf-span-12 { grid-column: span 12; }

.pf-bento-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 14px;
}

.pf-icon-pill {
    width: 42px;
    height: 42px;
    border-radius: 13px;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.10);
    display: flex;
    align-items: center;
    justify-content: center;
    color: var(--accent-lime);
}

.pf-bento-num {
    font-family: var(--font-mono);
    font-size: 0.76rem;
    color: var(--text-muted);
    font-weight: 700;
    letter-spacing: 0.06em;
}

.pf-bento-title {
    font-family: var(--font-heading);
    font-weight: 700;
    font-size: 1.24rem;
    color: var(--text-primary);
    margin: 0 0 8px 0;
    letter-spacing: -0.02em;
}

.pf-bento-copy {
    font-size: 0.91rem;
    line-height: 1.55;
    color: var(--text-secondary);
    margin: 0;
}

.pf-bento-infographic {
    border-radius: 16px;
    overflow: hidden;
}

.pf-bento-wide-row {
    display: grid;
    grid-template-columns: 1fr 1.15fr;
    gap: 22px;
    align-items: center;
}

.pf-bento-link {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-family: var(--font-mono);
    font-size: 0.78rem;
    font-weight: 700;
    color: var(--accent-lime);
    text-transform: uppercase;
    letter-spacing: 0.06em;
}

div[class*="st-key-section_"] {
    border-radius: 32px !important;
    padding: 36px 32px !important;
    margin-bottom: 64px !important;
    box-shadow: 0 28px 80px rgba(0, 0, 0, 0.58) !important;
    position: relative !important;
}

div[class*="st-key-section_assessment"] {
    background:
        radial-gradient(circle at 8% 8%, rgba(139, 92, 246, 0.16), transparent 46%),
        linear-gradient(160deg, #121421 0%, #0A0B10 100%) !important;
    border: 1px solid rgba(139, 92, 246, 0.30) !important;
    border-top: 3px solid var(--accent-violet) !important;
}

div[class*="st-key-section_workout"] {
    background:
        radial-gradient(circle at 92% 10%, rgba(217, 255, 0, 0.10), transparent 44%),
        linear-gradient(170deg, #11131B 0%, #07080B 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.10) !important;
    border-left: 4px solid var(--accent-lime) !important;
}

div[class*="st-key-section_meal"] {
    background:
        radial-gradient(circle at 50% 0%, rgba(139, 92, 246, 0.15), transparent 55%),
        linear-gradient(180deg, #13111E 0%, #0B0C11 100%) !important;
    border: 1px solid rgba(139, 92, 246, 0.28) !important;
    border-bottom: 3px solid rgba(217, 255, 0, 0.55) !important;
}

div[class*="st-key-section_analysis"] {
    background-color: #06070A !important;
    background-image:
        radial-gradient(rgba(255, 255, 255, 0.055) 1px, transparent 1px),
        radial-gradient(circle at 18% 20%, rgba(217, 255, 0, 0.08), transparent 42%) !important;
    background-size: 24px 24px, 100% 100% !important;
    border: 1.5px solid rgba(217, 255, 0, 0.30) !important;
}

div[class*="st-key-section_recovery"] {
    background:
        radial-gradient(circle at 86% 85%, rgba(139, 92, 246, 0.18), transparent 48%),
        linear-gradient(145deg, #0E111D 0%, #08090F 100%) !important;
    border: 1px solid rgba(167, 139, 250, 0.26) !important;
    border-right: 4px solid var(--accent-violet) !important;
}

div[class*="st-key-section_insights"] {
    background:
        radial-gradient(circle at 50% 100%, rgba(217, 255, 0, 0.09), transparent 50%),
        linear-gradient(180deg, #0F1017 0%, #07080C 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.11) !important;
    border-top: 2px solid rgba(217, 255, 0, 0.5) !important;
}

.pf-tool-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    gap: 20px;
    padding: 0 0 22px 0;
    margin-bottom: 22px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    flex-wrap: wrap;
}

.pf-tool-header.centered {
    flex-direction: column;
    align-items: center;
    text-align: center;
}

.pf-tool-meta {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 10px;
}

.pf-step-badge {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    font-weight: 700;
    padding: 5px 12px;
    border-radius: var(--radius-pill);
    background: var(--accent-violet-soft);
    color: #C4B5FD;
    border: 1px solid var(--border-violet);
    letter-spacing: 0.08em;
}

.pf-step-badge.lime {
    background: var(--accent-lime-soft);
    color: var(--accent-lime);
    border-color: var(--border-lime);
}

.pf-tool-title {
    font-family: var(--font-display);
    font-weight: 800;
    font-size: clamp(1.65rem, 3vw, 2.4rem);
    letter-spacing: -0.03em;
    color: var(--text-primary);
    margin: 0;
}

.pf-tool-sub {
    color: var(--text-secondary);
    font-size: 0.95rem;
    margin: 6px 0 0 0;
    max-width: 640px;
}

.pf-status-chip {
    font-family: var(--font-mono);
    font-size: 0.76rem;
    padding: 8px 14px;
    border-radius: var(--radius-pill);
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid var(--border-subtle);
    color: var(--text-secondary);
    white-space: nowrap;
}

.pf-status-chip b {
    color: var(--accent-lime);
}

div[class*="st-key-panel_"] {
    background: rgba(15, 17, 25, 0.85) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: var(--radius-lg) !important;
    padding: 22px !important;
    box-shadow: 0 14px 36px rgba(0, 0, 0, 0.38) !important;
}

div[class*="st-key-panel_output"] {
    background: rgba(9, 10, 15, 0.92) !important;
    border: 1px solid rgba(139, 92, 246, 0.25) !important;
}

[data-testid="stForm"] {
    background: rgba(14, 16, 24, 0.88) !important;
    border: 1px solid rgba(255, 255, 255, 0.09) !important;
    border-radius: var(--radius-lg) !important;
    padding: 24px !important;
}

[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label {
    color: #E2E8F0 !important;
    font-family: var(--font-heading) !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
    letter-spacing: -0.01em !important;
}

[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea {
    background-color: #08090D !important;
    color: var(--text-primary) !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    border-radius: 14px !important;
    padding: 12px 14px !important;
    font-family: var(--font-body) !important;
    font-size: 0.94rem !important;
    transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
}

[data-testid="stTextInput"] input:focus,
[data-testid="stTextArea"] textarea:focus {
    border-color: var(--accent-violet) !important;
    box-shadow: 0 0 0 3px rgba(139, 92, 246, 0.22) !important;
}

[data-baseweb="select"] > div {
    background-color: #08090D !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    border-radius: 14px !important;
    color: var(--text-primary) !important;
}

[data-baseweb="select"] > div:focus-within {
    border-color: var(--accent-violet) !important;
    box-shadow: 0 0 0 3px rgba(139, 92, 246, 0.22) !important;
}

[data-baseweb="tag"] {
    background-color: rgba(139, 92, 246, 0.25) !important;
    border: 1px solid rgba(139, 92, 246, 0.5) !important;
    border-radius: 999px !important;
    color: #EDE9FE !important;
}

[data-testid="stSlider"] [role="slider"] {
    background-color: var(--accent-lime) !important;
    border: 2px solid #06070A !important;
    box-shadow: 0 0 14px rgba(217, 255, 0, 0.55) !important;
}

.stButton > button,
[data-testid="stFormSubmitButton"] > button {
    width: 100% !important;
    background: linear-gradient(135deg, #8B5CF6 0%, #6D28D9 100%) !important;
    color: #FFFFFF !important;
    border: 1px solid rgba(255, 255, 255, 0.16) !important;
    border-radius: var(--radius-pill) !important;
    padding: 0.78rem 1.45rem !important;
    font-family: var(--font-heading) !important;
    font-weight: 700 !important;
    font-size: 0.94rem !important;
    letter-spacing: 0.01em !important;
    transition: transform 0.2s ease, box-shadow 0.2s ease, filter 0.2s ease !important;
    box-shadow: 0 10px 28px rgba(109, 40, 217, 0.35) !important;
}

.stButton > button:hover,
[data-testid="stFormSubmitButton"] > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 14px 34px rgba(139, 92, 246, 0.52) !important;
    filter: brightness(1.08) !important;
}

[data-testid="stFormSubmitButton"] > button {
    background: var(--accent-lime) !important;
    color: #06070A !important;
    border-color: rgba(217, 255, 0, 0.5) !important;
    box-shadow: 0 10px 28px rgba(217, 255, 0, 0.22) !important;
}

[data-testid="stFormSubmitButton"] > button:hover {
    box-shadow: 0 14px 36px rgba(217, 255, 0, 0.42) !important;
}

[data-testid="stFileUploaderDropzone"] {
    background: #08090D !important;
    border: 1.5px dashed rgba(217, 255, 0, 0.42) !important;
    border-radius: 18px !important;
    padding: 20px !important;
    transition: border-color 0.2s ease, background 0.2s ease !important;
}

[data-testid="stFileUploaderDropzone"]:hover {
    border-color: var(--accent-violet) !important;
    background: rgba(139, 92, 246, 0.06) !important;
}

[data-testid="stFileUploaderDropzone"] button {
    background: rgba(255, 255, 255, 0.08) !important;
    color: var(--text-primary) !important;
    border: 1px solid rgba(255, 255, 255, 0.14) !important;
    border-radius: 999px !important;
}

div[class*="st-key-panel_output"] h1,
div[class*="st-key-panel_output"] h2,
div[class*="st-key-panel_output"] h3 {
    font-family: var(--font-heading) !important;
    color: var(--text-primary) !important;
    letter-spacing: -0.02em !important;
}

div[class*="st-key-panel_output"] strong {
    color: var(--accent-lime) !important;
}

div[class*="st-key-panel_output"] ul,
div[class*="st-key-panel_output"] ol {
    color: var(--text-secondary) !important;
}

.pf-hud-card {
    background: rgba(11, 13, 19, 0.9);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-lg);
    padding: 20px;
    margin-bottom: 14px;
}

.pf-hud-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 10px;
    margin-top: 14px;
}

.pf-pill-metric {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.07);
    border-radius: 14px;
    padding: 12px 14px;
}

.pf-pill-metric-label {
    font-family: var(--font-mono);
    font-size: 0.68rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--text-muted);
    margin-bottom: 4px;
}

.pf-pill-metric-val {
    font-size: 0.9rem;
    font-weight: 600;
    color: var(--text-primary);
    line-height: 1.35;
}

.pf-empty-state {
    border: 1px dashed rgba(255, 255, 255, 0.14);
    border-radius: 18px;
    padding: 36px 24px;
    text-align: center;
    background: rgba(255, 255, 255, 0.015);
}

.pf-empty-badge {
    display: inline-block;
    font-family: var(--font-mono);
    font-size: 0.72rem;
    color: #C4B5FD;
    background: rgba(139, 92, 246, 0.14);
    border: 1px solid rgba(139, 92, 246, 0.35);
    padding: 5px 12px;
    border-radius: 999px;
    margin-bottom: 12px;
}

.pf-empty-title {
    font-family: var(--font-heading);
    font-size: 1.15rem;
    font-weight: 700;
    color: var(--text-primary);
    margin: 0 0 6px 0;
}

.pf-empty-copy {
    font-size: 0.88rem;
    color: var(--text-secondary);
    max-width: 420px;
    margin: 0 auto;
    line-height: 1.5;
}

.pf-tag-strip {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-bottom: 12px;
}

.pf-tag {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 7px 14px;
    border-radius: 999px;
    font-size: 0.82rem;
    font-weight: 600;
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.10);
    color: var(--text-primary);
}

.pf-tag .dot-v {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--accent-violet);
}

.pf-tag .dot-l {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--accent-lime);
}

.pf-footer {
    margin-top: 24px;
    padding: 28px 30px;
    border-radius: var(--radius-lg);
    background: #0B0C10;
    border: 1px solid var(--border-subtle);
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 18px;
    flex-wrap: wrap;
}

.pf-footer-note {
    font-size: 0.84rem;
    color: var(--text-muted);
    margin: 0;
}

.pf-anim-ready .pf-reveal {
    opacity: 0;
    transform: translateY(24px);
    transition: opacity 0.65s cubic-bezier(0.22, 1, 0.36, 1), transform 0.65s cubic-bezier(0.22, 1, 0.36, 1);
}

.pf-anim-ready .pf-reveal.is-visible {
    opacity: 1;
    transform: translateY(0);
}

@supports (animation-timeline: view()) {
    .pf-reveal-css {
        animation: pfSlideUp linear both;
        animation-timeline: view();
        animation-range: entry 0% cover 22%;
    }
}

@keyframes pfSlideUp {
    from {
        opacity: 0.25;
        transform: translateY(22px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@media (max-width: 1024px) {
    .pf-hero-grid {
        grid-template-columns: 1fr;
    }
    .pf-span-7, .pf-span-5, .pf-span-4, .pf-span-6 {
        grid-column: span 6;
    }
}

@media (max-width: 768px) {
    [data-testid="stMainBlockContainer"],
    .block-container {
        padding: 112px 14px 48px 14px !important;
    }
    .pf-nav {
        padding: 10px 14px;
        flex-wrap: wrap;
        border-radius: 22px;
    }
    .pf-nav-links {
        order: 3;
        width: 100%;
        padding-top: 6px;
        border-top: 1px solid rgba(255, 255, 255, 0.06);
    }
    .pf-hero,
    .pf-showcase-band,
    div[class*="st-key-section_"] {
        padding: 26px 18px !important;
    }
    .pf-hero-stats {
        grid-template-columns: 1fr;
    }
    .pf-tele-row,
    .pf-hud-grid {
        grid-template-columns: 1fr;
    }
    .pf-span-7, .pf-span-5, .pf-span-4, .pf-span-6, .pf-span-12 {
        grid-column: span 12;
    }
    .pf-bento-wide-row {
        grid-template-columns: 1fr;
    }
}
</style>
"""


def inject_global_styles() -> None:
    st.html(GLOBAL_CSS)
