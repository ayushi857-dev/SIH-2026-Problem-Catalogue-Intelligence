"""Generate the README SVG assets (docs/banner.svg, architecture.svg, workflow.svg) from real project data.

Run from the project root:  python tools/build_assets.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from ui.diagrams import architecture_spec, render_svg, workflow_spec

DOCS = ROOT / "docs"
DATA = ROOT / "outputs" / "cleaned_sih_problem_statements.csv"


def banner(records: int, orgs: int, themes: int, software: float) -> str:
    stats = [(f"{records}", "problem statements"), (f"{orgs}", "organisations"), (f"{themes}", "themes"), (f"{software:.1f}%", "software")]
    cards = "".join(
        f'<g class="stat" style="animation-delay:{0.5 + i * 0.15}s"><rect x="{70 + i * 215}" y="278" width="195" height="86" rx="18" fill="#fff" fill-opacity=".12" stroke="#fff" stroke-opacity=".28"/>'
        f'<text x="{90 + i * 215}" y="323" font-size="34" font-weight="800" fill="#fff">{v}</text>'
        f'<text x="{90 + i * 215}" y="348" font-size="13" fill="#fff" fill-opacity=".85">{label}</text></g>'
        for i, (v, label) in enumerate(stats)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 420" width="1000" height="420" role="img" aria-label="SIH 2026 Problem Catalogue Intelligence banner">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1e3a8a"><animate attributeName="stop-color" values="#1e3a8a;#4c1d95;#1e3a8a" dur="12s" repeatCount="indefinite"/></stop>
<stop offset=".55" stop-color="#5b21b6"><animate attributeName="stop-color" values="#5b21b6;#2563eb;#5b21b6" dur="12s" repeatCount="indefinite"/></stop>
<stop offset="1" stop-color="#be185d"><animate attributeName="stop-color" values="#be185d;#7c3aed;#be185d" dur="12s" repeatCount="indefinite"/></stop></linearGradient>
<linearGradient id="title" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#c7d2fe"/></linearGradient>
<radialGradient id="g1" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#06b6d4" stop-opacity=".55"/><stop offset="1" stop-color="#06b6d4" stop-opacity="0"/></radialGradient>
<radialGradient id="g2" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#f472b6" stop-opacity=".5"/><stop offset="1" stop-color="#f472b6" stop-opacity="0"/></radialGradient>
<clipPath id="clip"><rect width="1000" height="420" rx="28"/></clipPath>
<style>text{{font-family:Inter,'Segoe UI',Helvetica,Arial,sans-serif}}
.fl{{animation:fl 9s ease-in-out infinite alternate}}.fl2{{animation:fl 12s ease-in-out infinite alternate-reverse}}
@keyframes fl{{from{{transform:translate(0,0)}}to{{transform:translate(-40px,30px)}}}}
@keyframes up{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
.t1{{animation:up .8s .1s both}}.t2{{animation:up .8s .25s both}}.t3{{animation:up .8s .4s both}}.stat{{animation:up .8s both}}
.bar{{transform-box:fill-box;transform-origin:bottom;animation:grow 1.6s cubic-bezier(.22,.8,.26,1) both}}
@keyframes grow{{from{{transform:scaleY(0)}}to{{transform:scaleY(1)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style></defs>
<g clip-path="url(#clip)"><rect width="1000" height="420" fill="url(#bg)"/>
<circle class="fl" cx="880" cy="60" r="190" fill="url(#g1)"/><circle class="fl2" cx="120" cy="420" r="210" fill="url(#g2)"/>
<g opacity=".12" stroke="#fff"><path d="M0 70H1000M0 140H1000M0 210H1000M0 280H1000M0 350H1000"/><path d="M100 0V420M200 0V420M300 0V420M400 0V420M500 0V420M600 0V420M700 0V420M800 0V420M900 0V420"/></g>
<g transform="translate(700 70)" opacity=".95"><rect width="230" height="160" rx="22" fill="#fff" fill-opacity=".14" stroke="#fff" stroke-opacity=".3"/>
<rect class="bar" x="24" y="90" width="24" height="46" rx="7" fill="#67e8f9" style="animation-delay:.6s"/><rect class="bar" x="60" y="62" width="24" height="74" rx="7" fill="#a5b4fc" style="animation-delay:.75s"/>
<rect class="bar" x="96" y="76" width="24" height="60" rx="7" fill="#c4b5fd" style="animation-delay:.9s"/><rect class="bar" x="132" y="40" width="24" height="96" rx="7" fill="#f9a8d4" style="animation-delay:1.05s"/>
<rect class="bar" x="168" y="54" width="24" height="82" rx="7" fill="#67e8f9" style="animation-delay:1.2s"/></g>
<g transform="translate(70 62)"><rect width="44" height="44" rx="13" fill="#fff" fill-opacity=".2" stroke="#fff" stroke-opacity=".4"/><text x="22" y="28" font-size="14" font-weight="800" fill="#fff" text-anchor="middle">SIH</text>
<text class="t1" x="58" y="19" font-size="12" font-weight="700" letter-spacing="2.4" fill="#fff" fill-opacity=".85">SMART INDIA HACKATHON 2026</text></g>
<text class="t1" x="70" y="170" font-size="50" font-weight="800" fill="url(#title)" letter-spacing="-1.2">Problem Catalogue</text>
<text class="t2" x="70" y="226" font-size="50" font-weight="800" fill="url(#title)" letter-spacing="-1.2">Intelligence Dashboard</text>
<text class="t3" x="70" y="260" font-size="16" fill="#fff" fill-opacity=".88">Reproducible analysis and an interactive Streamlit dashboard for the official SIH 2026 workbook.</text>
{cards}</g></svg>'''


def main() -> None:
    DOCS.mkdir(exist_ok=True)
    data = pd.read_csv(DATA)
    n, orgs, themes = len(data), data["Organization"].nunique(), data["Theme"].nunique()
    software = 100 * data["Category"].eq("Software").mean()
    figures = len(list((ROOT / "outputs" / "figures").glob("*.png")))
    (DOCS / "banner.svg").write_text(banner(n, orgs, themes, software), encoding="utf-8")
    nodes, edges, size = architecture_spec(n, 8, figures, 5)
    (DOCS / "architecture.svg").write_text(render_svg(nodes, edges, size, dark=True, background=True, interactive=False), encoding="utf-8")
    nodes, edges, size = workflow_spec(n, figures, 5)
    (DOCS / "workflow.svg").write_text(render_svg(nodes, edges, size, dark=True, background=True, interactive=False), encoding="utf-8")
    print("Wrote banner.svg, architecture.svg, workflow.svg to", DOCS)


if __name__ == "__main__":
    main()
