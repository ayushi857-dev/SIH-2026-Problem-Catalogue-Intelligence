"""Design tokens and global CSS for the SIH 2026 dashboard (light + dark)."""

from __future__ import annotations

from string import Template

import streamlit as st

from .icons import mask_uri

# One coordinated palette shared by CSS, Plotly charts and SVG diagrams.
PALETTE = {
    "blue": "#3b82f6",
    "indigo": "#6366f1",
    "violet": "#8b5cf6",
    "purple": "#7c3aed",
    "cyan": "#06b6d4",
    "teal": "#14b8a6",
    "pink": "#f472b6",
    "amber": "#f59e0b",
    "green": "#10b981",
    "red": "#f43f5e",
}
CATEGORY_COLORS = {"Software": PALETTE["indigo"], "Hardware": PALETTE["pink"]}
# Ordered series colours for multi-category charts.
SERIES = [
    PALETTE["blue"], PALETTE["violet"], PALETTE["cyan"], PALETTE["pink"],
    PALETTE["teal"], PALETTE["indigo"], PALETTE["amber"], PALETTE["purple"],
]

TOKENS = {
    "light": {
        "canvas": "#f4f6ff", "canvas2": "#eef2ff", "sidebar": "rgba(255,255,255,.72)",
        "surface": "#ffffff", "surface_glass": "rgba(255,255,255,.70)", "surface_alt": "#f7f8ff",
        "ink": "#0f172a", "muted": "#566079", "line": "rgba(99,102,241,.16)",
        "accent": "#5b5bf0", "accent_soft": "rgba(99,102,241,.10)",
        "shadow": "rgba(79,70,229,.10)", "shadow_strong": "rgba(79,70,229,.20)",
        "blob1": "rgba(99,102,241,.22)", "blob2": "rgba(6,182,212,.20)", "blob3": "rgba(244,114,182,.18)",
        "glow": "rgba(99,102,241,.10)", "grid": "rgba(79,70,229,.09)",
    },
    "dark": {
        "canvas": "#080a1c", "canvas2": "#0d1030", "sidebar": "rgba(14,16,40,.78)",
        "surface": "#12152f", "surface_glass": "rgba(22,25,56,.62)", "surface_alt": "#171a3a",
        "ink": "#e9ecff", "muted": "#9aa1c8", "line": "rgba(139,124,255,.22)",
        "accent": "#8b8cff", "accent_soft": "rgba(139,124,255,.14)",
        "shadow": "rgba(0,0,0,.35)", "shadow_strong": "rgba(124,58,237,.30)",
        "blob1": "rgba(124,58,237,.34)", "blob2": "rgba(59,130,246,.26)", "blob3": "rgba(244,114,182,.16)",
        "glow": "rgba(139,124,255,.14)", "grid": "rgba(139,124,255,.10)",
    },
}

NAV_ICONS = ["dashboard", "analytics", "search", "workflow", "shield"]

_CSS = Template(
    r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500&display=swap');
@property --angle { syntax: '<angle>'; initial-value: 0deg; inherits: false; }
:root {
  --canvas: $canvas; --canvas2: $canvas2; --sidebar: $sidebar; --surface: $surface;
  --glass: $surface_glass; --surface-alt: $surface_alt; --ink: $ink; --muted: $muted;
  --line: $line; --accent: $accent; --accent-soft: $accent_soft; --shadow: $shadow;
  --shadow-strong: $shadow_strong; --glow: $glow; --grid: $grid;
  --blue: #3b82f6; --indigo: #6366f1; --violet: #8b5cf6; --purple: #7c3aed; --cyan: #06b6d4;
  --teal: #14b8a6; --pink: #f472b6; --amber: #f59e0b; --green: #10b981; --red: #f43f5e;
  --grad-primary: linear-gradient(135deg, #3b82f6 0%, #6366f1 45%, #8b5cf6 100%);
  --grad-cool: linear-gradient(135deg, #06b6d4 0%, #3b82f6 100%);
  --grad-warm: linear-gradient(135deg, #8b5cf6 0%, #f472b6 100%);
  --grad-fresh: linear-gradient(135deg, #14b8a6 0%, #06b6d4 100%);
  --radius: 16px; --ease: cubic-bezier(.22,.8,.26,1);
  color-scheme: $scheme;
}
html, body, .stApp { font-family: 'Inter', 'Segoe UI', system-ui, -apple-system, sans-serif; }
code, pre, .mono { font-family: 'JetBrains Mono', ui-monospace, monospace; }

/* ---------- Canvas, animated gradient + floating decoration ---------- */
.stApp { background: var(--canvas); }
[data-testid="stAppViewContainer"] { background:
    radial-gradient(900px 520px at var(--mx, 85%) var(--my, 0%), var(--glow), transparent 60%),
    linear-gradient(160deg, var(--canvas) 0%, var(--canvas2) 100%);
  color: var(--ink); transition: background-color .4s ease, color .4s ease; }
[data-testid="stAppViewContainer"]::before { content: ""; position: fixed; inset: 0; z-index: 0; pointer-events: none;
  background-image: linear-gradient(var(--grid) 1px, transparent 1px), linear-gradient(90deg, var(--grid) 1px, transparent 1px);
  background-size: 56px 56px; mask-image: radial-gradient(ellipse at 50% 0%, #000 0%, transparent 70%); opacity: .55; }
.sih-blob { position: fixed; z-index: 0; pointer-events: none; border-radius: 50%; filter: blur(70px); will-change: transform; }
.sih-blob.b1 { width: 460px; height: 460px; top: -120px; right: -80px; background: $blob1; animation: float-a 22s ease-in-out infinite alternate; }
.sih-blob.b2 { width: 420px; height: 420px; bottom: -140px; left: 18%; background: $blob2; animation: float-b 26s ease-in-out infinite alternate; }
.sih-blob.b3 { width: 320px; height: 320px; top: 42%; right: 22%; background: $blob3; animation: float-a 30s ease-in-out infinite alternate-reverse; }
[data-testid="stHeader"] { background: transparent; }
[data-testid="stToolbar"], [data-testid="stAppDeployButton"], [data-testid="stMainMenu"], footer { display: none !important; }
.main .block-container { position: relative; z-index: 1; max-width: 1480px; padding: 1.1rem 2.2rem 3rem; }
[data-testid="stMain"] { animation: page-enter .55s var(--ease) both; }

/* ---------- Typography ---------- */
h1, h2, h3, h4 { color: var(--ink); letter-spacing: -.02em; }
[data-testid="stHeading"] h3, .stMarkdown h3 { font-size: 1.02rem !important; font-weight: 700 !important; margin: 0 0 .2rem !important; padding: 0 !important; }
p, label, .stMarkdown { color: var(--ink); }
.stCaption, [data-testid="stCaptionContainer"] { color: var(--muted) !important; }
.sih-kicker { display: inline-flex; align-items: center; gap: .4rem; color: var(--accent); font-size: .72rem; font-weight: 700; letter-spacing: .13em; text-transform: uppercase; }
.sih-kicker::before { content: ""; width: 18px; height: 2px; border-radius: 2px; background: var(--grad-primary); }
.sih-title { font-size: 2.05rem; line-height: 1.12; font-weight: 800; letter-spacing: -.035em; margin: .35rem 0 .45rem;
  background: linear-gradient(100deg, var(--ink) 0%, var(--ink) 40%, var(--accent) 100%); -webkit-background-clip: text; background-clip: text; color: transparent; }
.sih-copy { color: var(--muted); font-size: .95rem; margin: 0 0 1.1rem; max-width: 760px; }
.section-note { color: var(--muted); font-size: .82rem; margin: .2rem 0 .8rem; }

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] { background: var(--sidebar); backdrop-filter: blur(22px) saturate(140%); border-right: 1px solid var(--line);
  transition: background-color .4s ease, transform .35s var(--ease); }
[data-testid="stSidebar"] > div:first-child { padding-top: .9rem; }
.sih-brand { display: flex; align-items: center; gap: .75rem; padding: .2rem .1rem .6rem; }
.sih-mark { position: relative; display: grid; place-items: center; width: 42px; height: 42px; flex: 0 0 42px; color: #fff; font-weight: 800; font-size: .82rem;
  border-radius: 13px; background: var(--grad-primary); box-shadow: 0 8px 22px rgba(99,102,241,.38), inset 0 1px 0 rgba(255,255,255,.35); animation: glow-pulse 4s ease-in-out infinite; }
.sih-brand-copy { line-height: 1.2; }
.sih-brand-copy span { display: block; color: var(--muted); font-size: .66rem; letter-spacing: .1em; text-transform: uppercase; }
.sih-brand-copy strong { color: var(--ink); font-size: .98rem; font-weight: 750; }
.sidebar-label { color: var(--muted); font-size: .68rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; margin: .9rem 0 .45rem; opacity: .9; }
[data-testid="stRadioGroup"] { gap: .25rem; }
[data-testid="stSidebar"] [data-testid="stRadioOption"] { position: relative; width: 100%; border-radius: 12px; padding: .62rem .75rem .62rem 2.55rem; border: 1px solid transparent;
  transition: background-color .22s ease, transform .22s var(--ease), border-color .22s ease, box-shadow .22s ease; cursor: pointer; overflow: hidden; }
[data-testid="stSidebar"] [data-testid="stRadioOption"] > div > div:first-child { display: none; }
[data-testid="stSidebar"] [data-testid="stRadioOption"]::before { content: ""; position: absolute; left: .85rem; top: 50%; width: 18px; height: 18px; margin-top: -9px;
  background: var(--muted); -webkit-mask: var(--ico) center/contain no-repeat; mask: var(--ico) center/contain no-repeat; transition: background .22s ease, transform .3s var(--ease); }
[data-testid="stSidebar"] [data-testid="stRadioOption"] p { color: var(--muted); font-weight: 560; font-size: .9rem; transition: color .2s ease; }
[data-testid="stSidebar"] [data-testid="stRadioOption"]:hover { background: var(--accent-soft); transform: translateX(3px); }
[data-testid="stSidebar"] [data-testid="stRadioOption"]:hover::before { transform: scale(1.14) rotate(-4deg); background: var(--accent); }
[data-testid="stSidebar"] [data-testid="stRadioOption"][data-selected="true"] { background: var(--grad-primary); box-shadow: 0 10px 24px rgba(99,102,241,.35); border-color: rgba(255,255,255,.18); }
[data-testid="stSidebar"] [data-testid="stRadioOption"][data-selected="true"]::before { background: #fff; }
[data-testid="stSidebar"] [data-testid="stRadioOption"][data-selected="true"] p { color: #fff; font-weight: 700; }
$nav_icons
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p, [data-testid="stSidebar"] small { color: var(--muted); }
.source-pill { display: inline-flex; align-items: center; gap: .4rem; padding: .32rem .65rem; border-radius: 999px; color: var(--accent); background: var(--accent-soft); font-size: .74rem; font-weight: 650; border: 1px solid var(--line); }

/* ---------- Top bar ---------- */
.sih-topbrand { display: flex; align-items: center; gap: .7rem; min-height: 2.9rem; }
.sih-topbrand .sih-mark { width: 38px; height: 38px; flex-basis: 38px; border-radius: 12px; }
.sih-live { display: inline-flex; align-items: center; gap: .4rem; font-size: .72rem; color: var(--muted); }
.sih-live i { width: 8px; height: 8px; border-radius: 50%; background: var(--green); box-shadow: 0 0 0 0 rgba(16,185,129,.6); animation: ping 2.2s infinite; }

/* ---------- Glass cards, gradient borders ---------- */
[data-testid="stVerticalBlockBorderWrapper"] { background: var(--glass); backdrop-filter: blur(16px) saturate(150%); border: 1px solid var(--line); border-radius: var(--radius);
  box-shadow: 0 10px 34px var(--shadow); transition: transform .3s var(--ease), box-shadow .3s ease, border-color .3s ease; animation: rise .6s var(--ease) both; }
[data-testid="stVerticalBlockBorderWrapper"]:hover { border-color: color-mix(in srgb, var(--accent) 45%, var(--line)); box-shadow: 0 16px 44px var(--shadow-strong); transform: translateY(-2px); }
[data-testid="stVerticalBlockBorderWrapper"] [data-testid="stVerticalBlockBorderWrapper"] { animation: none; box-shadow: none; backdrop-filter: none; }
.stMetric { background: var(--glass); border: 1px solid var(--line); border-radius: 14px; padding: .85rem 1rem; box-shadow: 0 8px 24px var(--shadow); }
[data-testid="stMetricLabel"] { color: var(--muted) !important; } [data-testid="stMetricValue"] { color: var(--ink) !important; font-weight: 760; }

/* ---------- KPI cards ---------- */
.kpi-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 1rem; margin: .2rem 0 1.1rem; }
.kpi { position: relative; overflow: hidden; border-radius: var(--radius); padding: 1.05rem 1.15rem 1.05rem; color: #fff; isolation: isolate;
  background: var(--g); box-shadow: 0 14px 34px var(--gshadow, rgba(99,102,241,.3)); animation: rise .65s var(--ease) both; animation-delay: var(--d, 0ms);
  transition: transform .3s var(--ease), box-shadow .3s ease; }
.kpi::before { content: ""; position: absolute; inset: 0; z-index: -1; background: radial-gradient(120% 90% at 100% 0%, rgba(255,255,255,.28), transparent 55%); }
.kpi::after { content: ""; position: absolute; width: 140px; height: 140px; right: -40px; bottom: -60px; border-radius: 50%; background: rgba(255,255,255,.14); animation: float-a 9s ease-in-out infinite alternate; }
.kpi:hover { transform: translateY(-5px) scale(1.012); box-shadow: 0 22px 46px var(--gshadow, rgba(99,102,241,.4)); }
.kpi-top { display: flex; align-items: center; justify-content: space-between; margin-bottom: .75rem; }
.kpi-icon { display: grid; place-items: center; width: 36px; height: 36px; border-radius: 11px; background: rgba(255,255,255,.2); backdrop-filter: blur(6px); transition: transform .35s var(--ease); }
.kpi:hover .kpi-icon { transform: rotate(-8deg) scale(1.1); }
.kpi-label { font-size: .76rem; font-weight: 600; letter-spacing: .04em; text-transform: uppercase; opacity: .88; }
.kpi-value { font-size: 2.15rem; font-weight: 800; letter-spacing: -.035em; line-height: 1.05; font-variant-numeric: tabular-nums; }
.kpi-value.text { font-size: 1.12rem; line-height: 1.25; letter-spacing: -.01em; padding-top: .4rem; min-height: 2.6rem; }
.kpi-sub { margin-top: .4rem; font-size: .76rem; opacity: .88; }

/* ---------- Hero ---------- */
.hero { position: relative; overflow: hidden; display: grid; grid-template-columns: 1.35fr 1fr; align-items: center; gap: 1rem; padding: 1.7rem 2rem; margin-bottom: 1.1rem;
  border-radius: 22px; color: #fff; background: linear-gradient(120deg, #2f4cdd 0%, #5b3df5 48%, #8b3fd9 100%); box-shadow: 0 24px 60px rgba(91,61,245,.32); animation: rise .7s var(--ease) both; }
.hero::before { content: ""; position: absolute; inset: -40%; background: conic-gradient(from var(--angle), transparent 0 55%, rgba(255,255,255,.18) 70%, transparent 85%); animation: spin 14s linear infinite; }
.hero::after { content: ""; position: absolute; inset: 0; background: radial-gradient(60% 90% at 90% 10%, rgba(6,182,212,.35), transparent 60%), radial-gradient(50% 70% at 10% 110%, rgba(244,114,182,.30), transparent 60%); }
.hero > * { position: relative; z-index: 1; }
.hero .sih-kicker { color: rgba(255,255,255,.85); } .hero .sih-kicker::before { background: #fff; }
.hero h1 { color: #fff; font-size: 2.15rem; font-weight: 800; letter-spacing: -.035em; line-height: 1.1; margin: .5rem 0 .6rem; padding: 0; }
.hero p { color: rgba(255,255,255,.86); font-size: .96rem; margin: 0 0 1rem; max-width: 520px; }
.hero .chips { display: flex; flex-wrap: wrap; gap: .5rem; }
.chip { display: inline-flex; align-items: center; gap: .4rem; padding: .34rem .75rem; border-radius: 999px; font-size: .76rem; font-weight: 600; color: #fff; background: rgba(255,255,255,.16); border: 1px solid rgba(255,255,255,.28); backdrop-filter: blur(8px); }
.hero-art { display: flex; justify-content: center; } .hero-art svg { width: 100%; max-width: 360px; height: auto; overflow: visible; }

/* ---------- Pills, progress, timeline, quick actions ---------- */
.pill { display: inline-flex; align-items: center; gap: .35rem; padding: .22rem .6rem; border-radius: 999px; font-size: .72rem; font-weight: 650; }
.pill.ok { color: var(--green); background: rgba(16,185,129,.12); } .pill.warn { color: var(--amber); background: rgba(245,158,11,.14); }
.pill.info { color: var(--cyan); background: rgba(6,182,212,.13); } .pill.bad { color: var(--red); background: rgba(244,63,94,.13); }
.prog { margin: .62rem 0; } .prog-head { display: flex; justify-content: space-between; align-items: baseline; font-size: .82rem; margin-bottom: .32rem; }
.prog-head b { font-weight: 650; } .prog-head span { color: var(--muted); font-variant-numeric: tabular-nums; }
.prog-track { height: 9px; border-radius: 99px; background: var(--accent-soft); overflow: hidden; }
.prog-fill { height: 100%; width: var(--w); border-radius: 99px; background: var(--c, var(--grad-primary)); transform-origin: left; animation: grow 1.3s var(--ease) both; animation-delay: var(--d, 0ms); position: relative; }
.prog-fill::after { content: ""; position: absolute; inset: 0; background: linear-gradient(90deg, transparent, rgba(255,255,255,.45), transparent); transform: translateX(-100%); animation: shimmer 3.2s ease-in-out infinite; }
.timeline { position: relative; margin: .3rem 0 0 .35rem; padding-left: 1.25rem; border-left: 2px solid var(--line); }
.tl-item { position: relative; padding: 0 0 .95rem; animation: rise .6s var(--ease) both; animation-delay: var(--d, 0ms); }
.tl-item::before { content: ""; position: absolute; left: calc(-1.25rem - 7px); top: .22rem; width: 12px; height: 12px; border-radius: 50%; background: var(--c, var(--indigo)); box-shadow: 0 0 0 4px var(--accent-soft), 0 0 14px var(--c, var(--indigo)); }
.tl-item b { display: block; font-size: .85rem; font-weight: 650; } .tl-item span { color: var(--muted); font-size: .76rem; }
.mini-list { display: flex; flex-direction: column; gap: .55rem; }
.rec { display: grid; grid-template-columns: auto 1fr; gap: .75rem; align-items: center; padding: .62rem .75rem; border-radius: 12px; border: 1px solid var(--line); background: var(--surface-alt);
  transition: transform .25s var(--ease), border-color .25s ease, box-shadow .25s ease; animation: rise .55s var(--ease) both; animation-delay: var(--d, 0ms); }
.rec:hover { transform: translateX(4px); border-color: var(--accent); box-shadow: 0 8px 20px var(--shadow); }
.rec .dot { width: 34px; height: 34px; border-radius: 10px; display: grid; place-items: center; color: #fff; font-size: .62rem; font-weight: 800; background: var(--c, var(--grad-primary)); }
.rec b { font-size: .83rem; font-weight: 640; line-height: 1.3; display: block; }
.rec span { font-size: .72rem; color: var(--muted); }
.qa-card { border-radius: 14px; padding: .8rem .95rem; border: 1px solid var(--line); background: var(--surface-alt); margin-bottom: .35rem; }
.qa-card b { display: flex; align-items: center; gap: .45rem; font-size: .88rem; } .qa-card span { color: var(--muted); font-size: .76rem; }
.qa-card svg { color: var(--accent); }
.empty { text-align: center; padding: 2.2rem 1rem; color: var(--muted); border: 1.5px dashed var(--line); border-radius: var(--radius); }

/* ---------- Skeleton ---------- */
.skeleton { position: relative; overflow: hidden; border-radius: 14px; background: var(--accent-soft); }
.skeleton::after { content: ""; position: absolute; inset: 0; background: linear-gradient(90deg, transparent, rgba(255,255,255,.35), transparent); animation: shimmer 1.4s infinite; }

/* ---------- Inputs and buttons ---------- */
[data-testid="stTextInput"] [data-baseweb="input"], [data-testid="stTextInputRootElement"], [data-testid="stSelectbox"] [role="group"], [data-testid="stMultiSelect"] [role="group"], [data-testid="stNumberInput"] [data-baseweb="input"] {
  background: var(--surface) !important; border-color: var(--line) !important; border-radius: 12px !important; transition: box-shadow .2s ease, border-color .2s ease; }
[data-testid="stTextInput"] input, [data-testid="stSelectbox"] input, [data-testid="stMultiSelect"] input, [data-testid="stNumberInput"] input { background: transparent !important; color: var(--ink) !important; -webkit-text-fill-color: var(--ink); }
[data-testid="stTextInputRootElement"]:focus-within, [data-testid="stSelectbox"] [role="group"]:focus-within, [data-testid="stMultiSelect"] [role="group"]:focus-within { border-color: var(--accent) !important; box-shadow: 0 0 0 3px var(--accent-soft) !important; }
[data-testid="stTextInput"] input::placeholder, [data-testid="stSelectbox"] input::placeholder, [data-testid="stMultiSelect"] input::placeholder { color: var(--muted) !important; -webkit-text-fill-color: var(--muted); opacity: .85 !important; }
[data-testid="stSelectbox"] svg, [data-testid="stMultiSelect"] svg { color: var(--muted); }
[data-testid="stMultiSelectTagsContainer"] [role="row"], [data-testid="stMultiSelect"] [data-rac][role="gridcell"] { color: var(--accent); }
[data-testid="stPopoverBody"], .react-aria-Popover, [role="listbox"], [data-baseweb="popover"] > div, [data-baseweb="menu"], ul[role="listbox"], [data-testid="stDialog"] > div, div[role="dialog"] {
  background: var(--surface) !important; color: var(--ink) !important; border: 1px solid var(--line) !important; border-radius: 16px !important; box-shadow: 0 24px 60px var(--shadow-strong) !important; }
[data-testid="stPopoverBody"] { animation: pop .28s var(--ease) both; }
div[role="dialog"] { animation: pop .32s var(--ease) both; }
[role="option"] { color: var(--ink) !important; background: transparent !important; border-radius: 8px; } [role="option"]:hover, [role="option"][data-focused="true"], [role="option"][data-hovered="true"] { background: var(--accent-soft) !important; }
.stButton > button, .stDownloadButton > button, [data-testid="stPopoverButton"], [data-testid="stBaseButton-secondary"], [data-testid="stBaseButton-primary"] {
  border-radius: 12px; font-weight: 620; min-height: 2.5rem; transition: transform .18s var(--ease), box-shadow .25s ease, background .25s ease, border-color .25s ease; position: relative; overflow: hidden; }
.stButton > button[kind="secondary"], .stDownloadButton > button[kind="secondary"], [data-testid="stPopoverButton"] { background: var(--surface); color: var(--ink); border: 1px solid var(--line); }
.stButton > button[kind="secondary"]:hover, [data-testid="stPopoverButton"]:hover { border-color: var(--accent); color: var(--accent); box-shadow: 0 8px 22px var(--shadow); transform: translateY(-2px); }
.stButton > button[kind="primary"], .stDownloadButton > button[kind="primary"] { background: var(--grad-primary); color: #fff; border: none; box-shadow: 0 10px 24px rgba(99,102,241,.38); }
.stButton > button[kind="primary"]:hover, .stDownloadButton > button[kind="primary"]:hover { transform: translateY(-2px); box-shadow: 0 16px 34px rgba(99,102,241,.5), 0 0 0 4px rgba(99,102,241,.16); color: #fff; }
.stButton > button:active, .stDownloadButton > button:active { transform: translateY(0) scale(.97); }
.stButton > button:focus-visible, .stDownloadButton > button:focus-visible, [data-testid="stPopoverButton"]:focus-visible { outline: none; box-shadow: 0 0 0 3px var(--accent-soft), 0 0 0 5px var(--accent); }
.stButton > button:disabled, .stDownloadButton > button:disabled { opacity: .45; cursor: not-allowed; transform: none; box-shadow: none; }
.stButton > button svg, .stDownloadButton > button svg, [data-testid="stPopoverButton"] svg { transition: transform .3s var(--ease); }
.stButton > button:hover svg, .stDownloadButton > button:hover svg { transform: translateX(2px) scale(1.12); }
[data-testid="stPopoverButton"] p { color: inherit; }
/* Animated theme toggle */
[data-testid="stCheckbox"] label { gap: .5rem; } [data-testid="stCheckbox"] label > div:nth-of-type(1) { transition: background .35s ease, box-shadow .35s ease; }
[data-testid="stCheckbox"] label:has(input[role="switch"]:checked) > div:nth-of-type(1) { background: var(--grad-primary) !important; box-shadow: 0 0 14px rgba(124,58,237,.55); }
[data-testid="stCheckbox"] label:has(input[role="switch"]:not(:checked)) > div:nth-of-type(1) { background: linear-gradient(135deg,#fbbf24,#fb923c) !important; box-shadow: 0 0 12px rgba(251,146,60,.45); }
[data-testid="stCheckbox"] label > div:nth-of-type(1) > div { transition: transform .35s var(--ease); }
[data-testid="stCheckbox"] p { color: var(--muted); font-size: .82rem; font-weight: 600; }
[data-testid="stAlert"] { border-radius: 14px; border: 1px solid var(--line); }
[data-testid="stExpander"] { border: 1px solid var(--line) !important; border-radius: 14px !important; background: var(--glass); }
[data-testid="stDataFrame"] { border-radius: 14px; overflow: hidden; border: 1px solid var(--line); }
hr { border-color: var(--line) !important; }
[data-testid="stPlotlyChart"] { animation: chart-in .9s var(--ease) both; animation-delay: .12s; }
iframe[title="st.iframe"], iframe[title*="components"] { color-scheme: normal; }
.diagram-frame { border-radius: var(--radius); }

/* ---------- Keyframes ---------- */
@keyframes rise { from { opacity: 0; transform: translateY(14px) scale(.985); } to { opacity: 1; transform: none; } }
@keyframes page-enter { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: none; } }
@keyframes chart-in { from { opacity: 0; transform: translateY(18px) scaleY(.96); filter: blur(4px); } to { opacity: 1; transform: none; filter: none; } }
@keyframes pop { from { opacity: 0; transform: translateY(-6px) scale(.96); } to { opacity: 1; transform: none; } }
@keyframes grow { from { transform: scaleX(0); } to { transform: scaleX(1); } }
@keyframes shimmer { 0% { transform: translateX(-100%); } 60%, 100% { transform: translateX(100%); } }
@keyframes spin { to { --angle: 360deg; } }
@keyframes float-a { from { transform: translate3d(0,0,0) scale(1); } to { transform: translate3d(-40px, 50px, 0) scale(1.12); } }
@keyframes float-b { from { transform: translate3d(0,0,0) scale(1); } to { transform: translate3d(60px, -40px, 0) scale(1.08); } }
@keyframes glow-pulse { 0%, 100% { box-shadow: 0 8px 22px rgba(99,102,241,.38), inset 0 1px 0 rgba(255,255,255,.35); } 50% { box-shadow: 0 8px 30px rgba(139,92,246,.65), inset 0 1px 0 rgba(255,255,255,.35); } }
@keyframes ping { 0% { box-shadow: 0 0 0 0 rgba(16,185,129,.55); } 70%, 100% { box-shadow: 0 0 0 9px rgba(16,185,129,0); } }
@keyframes bob { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-9px); } }
@keyframes draw { to { stroke-dashoffset: 0; } }
.art-float { animation: bob 6s ease-in-out infinite; } .art-float.d2 { animation-duration: 7.5s; animation-delay: -2s; } .art-float.d3 { animation-duration: 5s; animation-delay: -1s; }
@supports (animation-timeline: view()) {
  .reveal { animation: rise linear both; animation-timeline: view(); animation-range: entry 0% entry 35%; }
}

/* ---------- Robustness: no letter-by-letter wrapping, no horizontal scroll ---------- */
[data-testid="stMain"], [data-testid="stAppViewContainer"], [data-testid="stMainBlockContainer"] { overflow-x: hidden !important; }
[data-testid="stPopoverButton"], [data-testid="stPopoverButton"] p, .stButton > button p, .stDownloadButton > button p { white-space: nowrap !important; word-break: normal !important; overflow-wrap: normal !important; }
[data-testid="stPopoverButton"] { min-width: 0; width: 100%; padding-left: .6rem; padding-right: .6rem; }
[data-testid="stCheckbox"] label, [data-testid="stCheckbox"] p { white-space: nowrap !important; word-break: normal !important; }
[data-testid="stColumn"] { min-width: 0; }
/* ---------- Responsive ---------- */
@media (max-width: 1100px) { .kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } .hero { grid-template-columns: 1fr; } .hero-art { display: none; } }
@media (max-width: 760px) {
  .main .block-container { padding: .8rem .85rem 2rem; }
  .sih-title { font-size: 1.55rem; } .hero { padding: 1.25rem 1.2rem; border-radius: 18px; } .hero h1 { font-size: 1.55rem; }
  .kpi-grid { gap: .65rem; } .kpi { padding: .8rem .85rem; } .kpi-value { font-size: 1.6rem; } .kpi-value.text { font-size: .98rem; }
  [data-testid="stHorizontalBlock"] { flex-wrap: wrap; gap: .6rem !important; }
  [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] { min-width: calc(50% - .6rem) !important; flex: 1 1 calc(50% - .6rem) !important; }
  .sih-hide-sm { display: none !important; }
}
@media (max-width: 520px) { [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] { min-width: 100% !important; flex-basis: 100% !important; } .kpi-grid { grid-template-columns: repeat(2, minmax(0,1fr)); } }
html, body, .stApp { overflow-x: hidden; max-width: 100vw; }
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; scroll-behavior: auto !important; }
}
</style>
<div class="sih-blob b1"></div><div class="sih-blob b2"></div><div class="sih-blob b3"></div>
"""
)


def inject_css(dark: bool) -> None:
    """Inject the full design system for the active theme."""
    tokens = dict(TOKENS["dark" if dark else "light"])
    nav = "\n".join(
        f'[data-testid="stRadioGroup"] > div:nth-child({i + 1}) [data-testid="stRadioOption"] {{ --ico: {mask_uri(name)}; }}'
        for i, name in enumerate(NAV_ICONS)
    )
    css = _CSS.substitute(**tokens, scheme="dark" if dark else "light", nav_icons=nav)
    extra = (
        '<style>[data-testid="stDataFrame"] { filter: invert(.92) hue-rotate(180deg) saturate(1.1); }'
        '[data-testid="stDataFrame"] { background: #fff; }</style>'
        if dark else ""
    )
    code = '<style>[data-testid="stCode"] pre, [data-testid="stCode"] code { background: var(--surface-alt) !important; color: var(--ink) !important; border-radius: 10px; }</style>'
    st.markdown(css + extra + code, unsafe_allow_html=True)
