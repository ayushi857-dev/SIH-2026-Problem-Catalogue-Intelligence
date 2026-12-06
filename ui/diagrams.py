"""Architecture / workflow diagrams drawn as SVG from the project's real structure.

Every node below maps to an actual file, function or data artefact in this repository.
The same specs feed the interactive in-app viewer (pan / zoom / hover) and the static,
animated SVGs shipped in ``docs/`` for the GitHub README.
"""

from __future__ import annotations

from dataclasses import dataclass
from html import escape

GRADIENTS = {
    "source": ("#06b6d4", "#3b82f6"),
    "process": ("#6366f1", "#8b5cf6"),
    "output": ("#14b8a6", "#06b6d4"),
    "app": ("#8b5cf6", "#f472b6"),
    "lib": ("#475569", "#64748b"),
    "user": ("#f59e0b", "#f472b6"),
}


@dataclass(frozen=True)
class Node:
    key: str
    x: int
    y: int
    title: str
    sub: str
    kind: str
    desc: str
    w: int = 200
    h: int = 96


@dataclass(frozen=True)
class Edge:
    a: str
    b: str
    label: str = ""
    sides: str = "rl"  # anchor sides on a and b: r/l/t/b
    dashed: bool = False


def architecture_spec(n_records: int, n_columns: int, n_figures: int, n_pages: int) -> tuple[list[Node], list[Edge], tuple[int, int]]:
    nodes = [
        Node("src", 30, 170, "SIH workbook (.xlsx)", f"Problem Statements sheet · {n_records} rows · {n_columns} columns", "source",
             "Official catalogue read from the 'Problem Statements' worksheet. It is the only data source."),
        Node("script", 280, 170, "Analysis pipeline", "sih_real_world_analysis.py", "process",
             "Validates the schema, cleans types, profiles quality, runs EDA and exports every artefact."),
        Node("out", 530, 170, "outputs/", f"cleaned CSV · summary tables · report · {n_figures} figures", "output",
             "Reproducible files written by the pipeline: cleaned_sih_problem_statements.csv, KPI/quality CSVs, analysis_report.md and figures/."),
        Node("app", 780, 170, "Streamlit app", "app.py", "app",
             "Loads the cleaned CSV (cached), applies sidebar filters and search, then renders the pages."),
        Node("user", 1030, 170, "Browser", f"{n_pages} pages · light / dark theme", "user",
             "Dashboard, Analytics, Problem explorer, Architecture and Data quality views."),
        Node("libs", 280, 360, "Python stack", "pandas · numpy · matplotlib · seaborn · openpyxl", "lib",
             "Libraries used by the analysis script (see requirements.txt)."),
        Node("ui", 780, 360, "ui/ package", "theme · charts · components · diagrams · Plotly", "lib",
             "Design tokens, Plotly chart builders, HTML components and the SVG diagram renderer used by app.py."),
    ]
    edges = [
        Edge("src", "script", "read_excel"),
        Edge("script", "out", "write CSV · MD · PNG"),
        Edge("out", "app", "read_csv"),
        Edge("app", "user", "render"),
        Edge("app", "script", "first launch: run if CSV missing", "tt", True),
        Edge("libs", "script", "", "tb"),
        Edge("ui", "app", "", "tb"),
    ]
    return nodes, edges, (1260, 500)


def workflow_spec(n_records: int, n_figures: int, n_pages: int) -> tuple[list[Node], list[Edge], tuple[int, int]]:
    row1, row2 = 50, 250
    xs = [30, 275, 520, 765, 1010]
    nodes = [
        Node("load", xs[0], row1, "1 · Load workbook", "pd.read_excel('Problem Statements')", "source", f"Reads {n_records} official records from the workbook.", 215),
        Node("validate", xs[1], row1, "2 · Validate schema", "8 expected columns", "source", "Raises a clear error if the worksheet or any expected column is missing.", 215),
        Node("clean", xs[2], row1, "3 · Clean & type", "whitespace · IDs · date · 0/500 split", "process", "Normalises whitespace only (official wording is never rewritten), parses the deadline and splits submitted/capacity.", 215),
        Node("profile", xs[3], row1, "4 · Quality profiling", "missing · duplicates · IQR", "process", "Counts missing cells, duplicate identifiers and repeated titles; IQR outlier checks on varying fields.", 215),
        Node("eda", xs[4], row1, "5 · EDA & statistics", "crosstab · Cramér's V · keywords", "process", "Theme and organisation counts, Category × Theme crosstab, correlation of varying numeric fields, title keywords.", 215),
        Node("charts", xs[0], row2, "6 · Static figures", f"{n_figures} matplotlib / seaborn PNGs", "output", "Saved to outputs/figures/.", 215),
        Node("export", xs[1], row2, "7 · Export", "CSV tables + analysis_report.md", "output", "cleaned_sih_problem_statements.csv, KPI, quality, anomaly, keyword and crosstab tables, plus the Markdown report.", 215),
        Node("appload", xs[2], row2, "8 · Dashboard load", "load_catalogue() · cached", "app", "app.py reads the cleaned CSV, validating required fields, and runs the pipeline first if it is missing.", 215),
        Node("filter", xs[3], row2, "9 · Filter & search", "category · theme · organisation · text", "app", "Sidebar filters and the global search produce the filtered DataFrame used by every page.", 215),
        Node("render", xs[4], row2, "10 · Render", f"{n_pages} pages · Plotly charts", "user", "Dashboard, Analytics, Problem explorer, Architecture, Data quality.", 215),
    ]
    edges = [
        Edge("load", "validate"), Edge("validate", "clean"), Edge("clean", "profile"), Edge("profile", "eda"),
        Edge("eda", "charts", "", "bt"), Edge("charts", "export"), Edge("export", "appload"), Edge("appload", "filter"), Edge("filter", "render"),
    ]
    return nodes, edges, (1260, 390)


def _anchor(node: Node, side: str) -> tuple[float, float]:
    return {
        "r": (node.x + node.w, node.y + node.h / 2), "l": (node.x, node.y + node.h / 2),
        "t": (node.x + node.w / 2, node.y), "b": (node.x + node.w / 2, node.y + node.h),
    }[side]


def _path(a: Node, b: Node, sides: str) -> tuple[str, tuple[float, float]]:
    (x1, y1), (x2, y2) = _anchor(a, sides[0]), _anchor(b, sides[1])
    if sides == "tt":  # arc over the top
        lift = 95
        d = f"M{x1:.0f},{y1:.0f} C{x1:.0f},{y1 - lift} {x2:.0f},{y2 - lift} {x2:.0f},{y2:.0f}"
        return d, ((x1 + x2) / 2, y1 - lift * 0.75 - 6)
    if sides in {"rl", "lr"}:
        mx = (x1 + x2) / 2
        d = f"M{x1:.0f},{y1:.0f} C{mx:.0f},{y1:.0f} {mx:.0f},{y2:.0f} {x2:.0f},{y2:.0f}"
        return d, (mx, min(a.y, b.y) - 18)
    my = (y1 + y2) / 2
    d = f"M{x1:.0f},{y1:.0f} C{x1:.0f},{my:.0f} {x2:.0f},{my:.0f} {x2:.0f},{y2:.0f}"
    return d, ((x1 + x2) / 2 + (8 if sides in {"tb", "bt"} and abs(x1 - x2) < 5 else 0), my)


def render_svg(nodes: list[Node], edges: list[Edge], size: tuple[int, int], dark: bool = True, *, background: bool = False, interactive: bool = True) -> str:
    """Return a self-contained animated SVG string."""
    by_key = {n.key: n for n in nodes}
    ink = "#e9ecff" if dark else "#0f172a"
    muted = "#9aa1c8" if dark else "#566079"
    edge_col = "#8b8cff" if dark else "#6366f1"
    pill_fill = "#171a3a" if dark else "#ffffff"
    defs = "".join(
        f'<linearGradient id="g-{k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
        for k, (c1, c2) in GRADIENTS.items()
    )
    defs += (
        f'<marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1,1 L9,5 L1,9 z" fill="{edge_col}"/></marker>'
        '<filter id="shadow" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="#4f46e5" flood-opacity=".35"/></filter>'
        '<radialGradient id="bgglow" cx="50%" cy="0%" r="90%"><stop offset="0" stop-color="#6366f1" stop-opacity=".22"/><stop offset="1" stop-color="#6366f1" stop-opacity="0"/></radialGradient>'
    )
    style = (
        "<style>"
        "text{font-family:Inter,'Segoe UI',system-ui,sans-serif}"
        ".edge{fill:none;stroke-width:2.2;stroke-linecap:round}"
        ".flow{stroke-dasharray:7 9;animation:flow 1.4s linear infinite}"
        ".flow.slow{animation-duration:2.6s}"
        ".node{animation:pop .7s cubic-bezier(.22,.8,.26,1) both;transform-box:fill-box;transform-origin:center;cursor:default}"
        ".node rect.card{transition:filter .25s,transform .25s}"
        ".node:hover rect.card{filter:brightness(1.12) drop-shadow(0 0 14px rgba(139,140,255,.8))}"
        ".node:hover{transform:translateY(-3px) scale(1.03)}"
        ".node{transition:transform .25s cubic-bezier(.22,.8,.26,1)}"
        "@keyframes flow{to{stroke-dashoffset:-32}}"
        "@keyframes pop{from{opacity:0;transform:translateY(10px) scale(.94)}to{opacity:1;transform:none}}"
        "@keyframes fade{from{opacity:0}to{opacity:1}}"
        ".lbl{animation:fade 1s .6s both}"
        "@media (prefers-reduced-motion:reduce){.flow,.node,.lbl{animation:none!important}}"
        "</style>"
    )
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size[0]} {size[1]}" width="{size[0]}" height="{size[1]}" role="img" aria-label="Project diagram">', f"<defs>{defs}</defs>{style}"]
    if background:
        parts.append(f'<rect width="{size[0]}" height="{size[1]}" rx="24" fill="#0b0d24"/><rect width="{size[0]}" height="{size[1]}" rx="24" fill="url(#bgglow)"/>')
    for i, edge in enumerate(edges):
        a, b = by_key[edge.a], by_key[edge.b]
        d, (lx, ly) = _path(a, b, edge.sides)
        opacity = ".55" if edge.dashed else ".85"
        parts.append(f'<path d="{d}" class="edge flow{" slow" if edge.dashed else ""}" stroke="{edge_col}" stroke-opacity="{opacity}" marker-end="url(#arrow)"/>')
        if edge.label:
            w = 7.1 * len(edge.label) + 18
            parts.append(
                f'<g class="lbl"><rect x="{lx - w / 2:.0f}" y="{ly - 11:.0f}" width="{w:.0f}" height="22" rx="11" fill="{pill_fill}" stroke="{edge_col}" stroke-opacity=".4"/>'
                f'<text x="{lx:.0f}" y="{ly + 4:.0f}" text-anchor="middle" font-size="11" font-weight="600" fill="{muted}">{escape(edge.label)}</text></g>'
            )
    for i, n in enumerate(nodes):
        tip = f'<title>{escape(n.title)} — {escape(n.desc)}</title>' if not interactive else ""
        attrs = f'data-title="{escape(n.title)}" data-desc="{escape(n.desc)}" data-sub="{escape(n.sub)}"' if interactive else ""
        parts.append(
            f'<g class="node" style="animation-delay:{i * 90}ms" {attrs}>{tip}'
            f'<rect class="card" x="{n.x}" y="{n.y}" width="{n.w}" height="{n.h}" rx="18" fill="url(#g-{n.kind})" filter="url(#shadow)"/>'
            f'<rect x="{n.x + 1}" y="{n.y + 1}" width="{n.w - 2}" height="{n.h - 2}" rx="17" fill="none" stroke="#fff" stroke-opacity=".22"/>'
            f'<text x="{n.x + 16}" y="{n.y + 34}" font-size="15" font-weight="750" fill="#fff">{escape(n.title)}</text>'
            f'{_wrap(n.sub, n.x + 16, n.y + 56, n.w - 28)}</g>'
        )
    parts.append("</svg>")
    _ = ink
    return "".join(parts)


def _wrap(text: str, x: int, y: int, width: int, size: int = 11) -> str:
    """Wrap text into <tspan> lines using a rough character-width estimate."""
    max_chars = max(12, int(width / (size * 0.56)))
    words, lines, current = text.split(" "), [], ""
    for word in words:
        if len(current) + len(word) + 1 > max_chars and current:
            lines.append(current)
            current = word
        else:
            current = f"{current} {word}".strip()
    if current:
        lines.append(current)
    lines = lines[:3]
    spans = "".join(f'<tspan x="{x}" dy="{0 if i == 0 else size + 3}">{escape(line)}</tspan>' for i, line in enumerate(lines))
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="#fff" fill-opacity=".88" font-weight="500">{spans}</text>'


def interactive_html(svg: str, dark: bool, height: int) -> str:
    """Wrap an SVG in a pan / zoom / hover viewer for `st.components.v1.html`."""
    bg = "#12152f" if dark else "#ffffff"
    ink = "#e9ecff" if dark else "#0f172a"
    muted = "#9aa1c8" if dark else "#566079"
    line = "rgba(139,124,255,.28)" if dark else "rgba(99,102,241,.22)"
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;height:100%;background:transparent;font-family:Inter,'Segoe UI',system-ui,sans-serif;overflow:hidden}}
#wrap{{position:relative;height:{height - 4}px;border-radius:18px;border:1px solid {line};background:{bg};overflow:hidden;cursor:grab;
 background-image:radial-gradient({line} 1px,transparent 1px);background-size:22px 22px}}
#wrap.drag{{cursor:grabbing}} svg{{width:100%;height:100%;display:block;touch-action:none}}
#tip{{position:absolute;pointer-events:none;max-width:300px;padding:.65rem .8rem;border-radius:12px;background:{bg};color:{ink};border:1px solid {line};
 box-shadow:0 14px 34px rgba(79,70,229,.3);font-size:12px;line-height:1.45;opacity:0;transform:translateY(4px);transition:opacity .18s,transform .18s}}
#tip.on{{opacity:1;transform:none}} #tip b{{display:block;font-size:13px;margin-bottom:2px}} #tip span{{color:{muted}}}
.ctl{{position:absolute;right:12px;top:12px;display:flex;gap:6px}}
.ctl button{{width:32px;height:32px;border-radius:10px;border:1px solid {line};background:{bg};color:{ink};font-size:16px;font-weight:700;cursor:pointer;transition:transform .15s,border-color .2s}}
.ctl button:hover{{transform:translateY(-2px);border-color:#6366f1}} .ctl button:active{{transform:scale(.94)}} .ctl button:focus-visible{{outline:2px solid #6366f1}}
.hint{{position:absolute;left:14px;bottom:10px;font-size:11px;color:{muted}}}
</style></head><body><div id="wrap">{svg}<div id="tip"></div>
<div class="ctl"><button id="zi" aria-label="Zoom in">+</button><button id="zo" aria-label="Zoom out">&minus;</button><button id="zr" aria-label="Reset view">&#8634;</button></div>
<div class="hint">Scroll to zoom · drag to pan · hover a node for details</div></div>
<script>
const wrap=document.getElementById('wrap'),svg=wrap.querySelector('svg'),tip=document.getElementById('tip');
const vb=svg.viewBox.baseVal,base={{x:vb.x,y:vb.y,w:vb.width,h:vb.height}};svg.removeAttribute('width');svg.removeAttribute('height');
let v={{...base}};const set=()=>svg.setAttribute('viewBox',`${{v.x}} ${{v.y}} ${{v.w}} ${{v.h}}`);
function zoom(f,cx,cy){{const nw=Math.min(base.w*2.2,Math.max(base.w/4,v.w*f)),r=nw/v.w;
 v={{x:cx-(cx-v.x)*r,y:cy-(cy-v.y)*r,w:nw,h:v.h*r}};set();}}
function pt(e){{const r=svg.getBoundingClientRect(),s=Math.max(v.w/r.width,v.h/r.height);return[v.x+(e.clientX-r.left)*s,v.y+(e.clientY-r.top)*s,s];}}
wrap.addEventListener('wheel',e=>{{e.preventDefault();const[x,y]=pt(e);zoom(e.deltaY>0?1.12:.89,x,y);}},{{passive:false}});
let drag=null;wrap.addEventListener('pointerdown',e=>{{drag={{x:e.clientX,y:e.clientY,vx:v.x,vy:v.y}};wrap.classList.add('drag');}});
window.addEventListener('pointerup',()=>{{drag=null;wrap.classList.remove('drag');}});
window.addEventListener('pointermove',e=>{{if(!drag)return;const r=svg.getBoundingClientRect(),s=Math.max(v.w/r.width,v.h/r.height);
 v.x=drag.vx-(e.clientX-drag.x)*s;v.y=drag.vy-(e.clientY-drag.y)*s;set();}});
const c=()=>[v.x+v.w/2,v.y+v.h/2];
document.getElementById('zi').onclick=()=>zoom(.8,...c());document.getElementById('zo').onclick=()=>zoom(1.25,...c());
document.getElementById('zr').onclick=()=>{{v={{...base}};set();}};
svg.querySelectorAll('.node').forEach(n=>{{
 n.addEventListener('pointerenter',()=>{{tip.innerHTML='<b>'+n.dataset.title+'</b><span>'+n.dataset.desc+'</span>';tip.classList.add('on');}});
 n.addEventListener('pointermove',e=>{{const r=wrap.getBoundingClientRect();let x=e.clientX-r.left+14,y=e.clientY-r.top+14;
  if(x+310>r.width)x=e.clientX-r.left-310;tip.style.left=x+'px';tip.style.top=y+'px';}});
 n.addEventListener('pointerleave',()=>tip.classList.remove('on'));}});
</script></body></html>"""
