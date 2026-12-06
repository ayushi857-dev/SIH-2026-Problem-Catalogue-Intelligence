"""Reusable HTML building blocks and the small JS bridge (theme persistence, counters, pointer glow)."""

from __future__ import annotations

import json
from html import escape

import streamlit as st
import streamlit.components.v1 as components

from .icons import icon

HERO_ART = """
<svg viewBox="0 0 380 260" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Dashboard illustration">
 <defs>
  <linearGradient id="ha1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#e0e7ff" stop-opacity=".9"/></linearGradient>
  <linearGradient id="ha2" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#6366f1"/><stop offset="1" stop-color="#06b6d4"/></linearGradient>
  <linearGradient id="ha3" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8b5cf6"/><stop offset="1" stop-color="#f472b6"/></linearGradient>
 </defs>
 <g class="art-float"><rect x="30" y="30" width="230" height="150" rx="20" fill="url(#ha1)"/>
  <rect x="48" y="48" width="70" height="8" rx="4" fill="#6366f1" opacity=".35"/>
  <rect x="52" y="120" width="22" height="42" rx="6" fill="url(#ha2)"/><rect x="84" y="96" width="22" height="66" rx="6" fill="url(#ha2)"/>
  <rect x="116" y="108" width="22" height="54" rx="6" fill="url(#ha2)"/><rect x="148" y="74" width="22" height="88" rx="6" fill="url(#ha2)"/>
  <rect x="180" y="88" width="22" height="74" rx="6" fill="url(#ha2)"/><rect x="212" y="62" width="22" height="100" rx="6" fill="url(#ha3)"/></g>
 <g class="art-float d2"><rect x="215" y="120" width="140" height="110" rx="20" fill="#0f172a" opacity=".82"/>
  <circle cx="285" cy="175" r="30" fill="none" stroke="#334155" stroke-width="12"/>
  <circle cx="285" cy="175" r="30" fill="none" stroke="url(#ha3)" stroke-width="12" stroke-linecap="round" stroke-dasharray="143 189" transform="rotate(-90 285 175)"/>
  <rect x="233" y="136" width="46" height="7" rx="3.5" fill="#fff" opacity=".5"/></g>
 <g class="art-float d3"><rect x="262" y="26" width="92" height="64" rx="16" fill="url(#ha3)"/>
  <path d="M276 70 l16 -16 l14 10 l22 -24" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="120" stroke-dashoffset="120" style="animation:draw 2.2s .6s ease forwards"/></g>
 <circle cx="40" cy="214" r="9" fill="#fff" opacity=".35" class="art-float d2"/><circle cx="176" cy="226" r="6" fill="#06b6d4" class="art-float"/>
</svg>
"""


def page_header(kicker: str, title: str, copy: str) -> None:
    st.markdown(
        f'<div class="sih-kicker">{escape(kicker)}</div><div class="sih-title">{escape(title)}</div><p class="sih-copy">{escape(copy)}</p>',
        unsafe_allow_html=True,
    )


def hero(title: str, copy: str, chips: list[str]) -> None:
    chip_html = "".join(f'<span class="chip">{escape(c)}</span>' for c in chips)
    st.markdown(
        f'<div class="hero"><div><span class="sih-kicker">Smart India Hackathon 2026</span><h1>{escape(title)}</h1>'
        f'<p>{escape(copy)}</p><div class="chips">{chip_html}</div></div><div class="hero-art">{HERO_ART}</div></div>',
        unsafe_allow_html=True,
    )


def kpi_cards(cards: list[dict]) -> None:
    """cards: dict(label, value, icon, grad, shadow, sub, count?, dec?, suffix?). Numeric values animate via the JS bridge."""
    html = ['<div class="kpi-grid">']
    for i, c in enumerate(cards):
        if "count" in c:
            value = (
                f'<div class="kpi-value" data-count="{c["count"]}" data-dec="{c.get("dec", 0)}" data-suffix="{escape(c.get("suffix", ""))}">'
                f'{escape(c["value"])}</div>'
            )
        else:
            value = f'<div class="kpi-value text">{escape(c["value"])}</div>'
        html.append(
            f'<div class="kpi" style="--g:{c["grad"]};--gshadow:{c["shadow"]};--d:{i * 80}ms">'
            f'<div class="kpi-top"><span class="kpi-label">{escape(c["label"])}</span><span class="kpi-icon">{icon(c["icon"], 18)}</span></div>'
            f'{value}<div class="kpi-sub">{escape(c.get("sub", ""))}</div></div>'
        )
    html.append("</div>")
    st.markdown("".join(html), unsafe_allow_html=True)


def progress_rows(rows: list[tuple[str, float, str, str]]) -> None:
    """rows: (label, percent 0-100, right-hand text, css gradient)."""
    html = []
    for i, (label, pct, right, grad) in enumerate(rows):
        pct = max(0.0, min(100.0, pct))
        html.append(
            f'<div class="prog"><div class="prog-head"><b>{escape(label)}</b><span>{escape(right)}</span></div>'
            f'<div class="prog-track"><div class="prog-fill" style="--w:{pct:.1f}%;--c:{grad};--d:{i * 110}ms"></div></div></div>'
        )
    st.markdown("".join(html), unsafe_allow_html=True)


def timeline(items: list[tuple[str, str, str]]) -> None:
    """items: (title, subtitle, colour)."""
    if not items:
        st.markdown('<div class="empty">No pipeline outputs found yet.</div>', unsafe_allow_html=True)
        return
    html = ['<div class="timeline">']
    for i, (title, sub, colour) in enumerate(items):
        html.append(f'<div class="tl-item" style="--c:{colour};--d:{i * 90}ms"><b>{escape(title)}</b><span>{escape(sub)}</span></div>')
    html.append("</div>")
    st.markdown("".join(html), unsafe_allow_html=True)


def record_list(rows: list[tuple[str, str, str, str]]) -> None:
    """rows: (badge, title, meta, colour)."""
    html = ['<div class="mini-list">']
    for i, (badge, title, meta, colour) in enumerate(rows):
        html.append(
            f'<div class="rec" style="--c:{colour};--d:{i * 70}ms"><div class="dot">{escape(badge)}</div>'
            f'<div><b>{escape(title)}</b><span>{escape(meta)}</span></div></div>'
        )
    html.append("</div>")
    st.markdown("".join(html), unsafe_allow_html=True)


def pill(text: str, kind: str = "ok") -> str:
    return f'<span class="pill {kind}">{escape(text)}</span>'


def skeleton(rows: int = 3) -> str:
    cards = "".join('<div class="skeleton" style="height:112px"></div>' for _ in range(4))
    bars = "".join('<div class="skeleton" style="height:240px;margin-top:1rem"></div>' for _ in range(rows - 1))
    return f'<div class="kpi-grid">{cards}</div>{bars}'


def bridge(dark: bool) -> None:
    """Zero-height script: persists the theme in localStorage, restores it on first load,
    animates KPI counters and drives the cursor-glow background. Runs in the parent document."""
    theme = "dark" if dark else "light"
    script = f"""<script>
(function() {{
  var P; try {{ P = window.parent; P.document; }} catch (e) {{ return; }}
  var theme = {json.dumps(theme)}, KEY = 'sih-theme';
  var url = new P.URL(P.location.href), stored = null;
  try {{ stored = P.localStorage.getItem(KEY); }} catch (e) {{}}
  if (!url.searchParams.has('theme') && stored && stored !== theme && P.sessionStorage.getItem('sih-restored') !== stored) {{
    // A different preference was saved on an earlier visit: restore it once.
    P.sessionStorage.setItem('sih-restored', stored);
    url.searchParams.set('theme', stored); P.location.replace(url.toString()); return;
  }}
  // Save the preference only once the URL carries it (user toggled) or nothing was stored yet.
  if (url.searchParams.has('theme') || !stored) {{ try {{ P.localStorage.setItem(KEY, theme); }} catch (e) {{}} }}
  if (P.__sihBridge) return; P.__sihBridge = true;
  var reduce = P.matchMedia && P.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function run(el) {{
    if (el.dataset.anim) return; el.dataset.anim = '1'; if (reduce) return;
    var to = parseFloat(el.dataset.count), dec = parseInt(el.dataset.dec || '0', 10), suf = el.dataset.suffix || '', t0 = null;
    function step(t) {{ if (t0 === null) t0 = t; var p = Math.min(1, (t - t0) / 1100), e = 1 - Math.pow(1 - p, 3);
      el.textContent = (to * e).toLocaleString('en-US', {{minimumFractionDigits: dec, maximumFractionDigits: dec}}) + suf;
      if (p < 1) P.requestAnimationFrame(step); }}
    P.requestAnimationFrame(step);
  }}
  function scan() {{ P.document.querySelectorAll('[data-count]').forEach(run); }}
  new P.MutationObserver(scan).observe(P.document.body, {{childList: true, subtree: true}}); scan();
  if (!reduce && P.matchMedia('(pointer: fine)').matches) {{
    var raf = null;
    P.document.addEventListener('pointermove', function(e) {{
      if (raf) return; raf = P.requestAnimationFrame(function() {{ raf = null;
        P.document.documentElement.style.setProperty('--mx', e.clientX + 'px');
        P.document.documentElement.style.setProperty('--my', e.clientY + 'px'); }});
    }}, {{passive: true}});
  }}
}})();
</script>"""
    components.html(script, height=0)
