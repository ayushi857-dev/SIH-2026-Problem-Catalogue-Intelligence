"""Plotly charts for the dashboard. All data comes from the cleaned catalogue; nothing is invented."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from .theme import CATEGORY_COLORS, PALETTE

CONFIG = {"displaylogo": False, "responsive": True, "modeBarButtonsToRemove": ["lasso2d", "select2d"]}


def _hex_to_rgb(value: str) -> tuple[int, int, int]:
    value = value.lstrip("#")
    return int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16)


def gradient_colors(n: int, start: str, end: str) -> list[str]:
    """Interpolate `n` colours between two hex colours (used for gradient-filled bars)."""
    if n <= 1:
        return [end] * max(n, 1)
    (r1, g1, b1), (r2, g2, b2) = _hex_to_rgb(start), _hex_to_rgb(end)
    return [
        f"rgb({round(r1 + (r2 - r1) * i / (n - 1))},{round(g1 + (g2 - g1) * i / (n - 1))},{round(b1 + (b2 - b1) * i / (n - 1))})"
        for i in range(n)
    ]


def _base(fig: go.Figure, dark: bool, height: int) -> go.Figure:
    ink = "#e9ecff" if dark else "#0f172a"
    muted = "#9aa1c8" if dark else "#566079"
    grid = "rgba(139,124,255,.13)" if dark else "rgba(79,70,229,.10)"
    fig.update_layout(
        template="plotly_dark" if dark else "plotly_white",
        height=height, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font={"color": ink, "family": "Inter, Segoe UI, sans-serif", "size": 12},
        margin={"l": 6, "r": 18, "t": 14, "b": 8},
        hoverlabel={"bgcolor": "#171a3a" if dark else "#ffffff", "bordercolor": "#8b8cff" if dark else "#6366f1",
                    "font": {"color": ink, "family": "Inter, sans-serif", "size": 12}},
        legend={"font": {"color": muted}, "bgcolor": "rgba(0,0,0,0)"},
        transition={"duration": 450, "easing": "cubic-in-out"}, hovermode="closest",
    )
    fig.update_xaxes(showgrid=True, gridcolor=grid, zeroline=False, showline=False, tickfont={"color": muted})
    fig.update_yaxes(showgrid=False, zeroline=False, showline=False, tickfont={"color": muted})
    return fig


def _show(fig: go.Figure, key: str) -> None:
    st.plotly_chart(fig, width="stretch", theme=None, config=CONFIG, key=key)


def empty_state(message: str = "No records match the current filters.") -> None:
    st.markdown(f'<div class="empty">{message}</div>', unsafe_allow_html=True)


def _short_org(name: str) -> str:
    """Use the acronym in trailing parentheses when the name is long, else truncate."""
    if len(name) <= 28:
        return name
    if name.endswith(")") and "(" in name:
        return name[name.rindex("(") + 1:-1]
    return name[:27] + "…"


def theme_chart(data: pd.DataFrame, dark: bool, key: str = "theme-volume") -> None:
    counts = data.groupby("Theme", as_index=False).size().rename(columns={"size": "Problem statements"}).sort_values("Problem statements")
    if counts.empty:
        return empty_state()
    fig = go.Figure(go.Bar(
        x=counts["Problem statements"], y=counts["Theme"], orientation="h", text=counts["Problem statements"], textposition="outside", cliponaxis=False,
        marker={"color": gradient_colors(len(counts), PALETTE["cyan"], PALETTE["purple"]), "cornerradius": 6},
        hovertemplate="<b>%{y}</b><br>Problem statements: %{x}<extra></extra>",
    ))
    fig.update_xaxes(range=[0, counts["Problem statements"].max() * 1.15])
    _show(_base(fig, dark, max(380, len(counts) * 27)), key)


def category_donut(data: pd.DataFrame, dark: bool, key: str = "category-mix") -> None:
    counts = data["Category"].value_counts().rename_axis("Category").reset_index(name="Statements")
    if counts.empty:
        return empty_state()
    fig = go.Figure(go.Pie(
        labels=counts["Category"], values=counts["Statements"], hole=0.7, sort=False, direction="clockwise",
        marker={"colors": [CATEGORY_COLORS.get(c, PALETTE["blue"]) for c in counts["Category"]], "line": {"color": "#12152f" if dark else "#ffffff", "width": 3}},
        textinfo="percent", textfont={"color": "#fff", "size": 13},
        hovertemplate="<b>%{label}</b><br>Problem statements: %{value}<br>Share: %{percent}<extra></extra>", pull=[0.02] * len(counts),
    ))
    fig.update_layout(showlegend=True, legend={"orientation": "h", "y": -0.04, "x": 0.5, "xanchor": "center"},
                      annotations=[{"text": f"<b>{len(data)}</b><br><span style='font-size:11px'>problem statements</span>", "x": 0.5, "y": 0.5, "showarrow": False,
                                    "font": {"size": 24, "color": "#e9ecff" if dark else "#0f172a"}}])
    _show(_base(fig, dark, 330), key)


def organisation_chart(data: pd.DataFrame, dark: bool, top: int = 10, key: str = "org-volume") -> None:
    counts = data["Organization"].value_counts().head(top).sort_values().rename_axis("Organization").reset_index(name="Problem statements")
    if counts.empty:
        return empty_state()
    short = counts["Organization"].apply(_short_org)
    fig = go.Figure(go.Bar(
        x=counts["Problem statements"], y=short, orientation="h", text=counts["Problem statements"], textposition="outside", cliponaxis=False,
        customdata=counts["Organization"], marker={"color": gradient_colors(len(counts), PALETTE["pink"], PALETTE["violet"]), "cornerradius": 6},
        hovertemplate="<b>%{customdata}</b><br>Problem statements: %{x}<extra></extra>",
    ))
    fig.update_xaxes(range=[0, counts["Problem statements"].max() * 1.18])
    _show(_base(fig, dark, max(330, len(counts) * 34)), key)


def title_distribution(data: pd.DataFrame, dark: bool, key: str = "title-length") -> None:
    if data.empty:
        return empty_state()
    fig = px.histogram(data, x="Title Word Count", color="Category", color_discrete_map=CATEGORY_COLORS, nbins=18, barmode="overlay", opacity=0.78)
    fig.update_traces(marker_line_width=0, hovertemplate="Title words: %{x}<br>Records: %{y}<extra>%{fullData.name}</extra>")
    fig.update_layout(xaxis_title="Words in official title", yaxis_title="Records", legend_title=None,
                      legend={"orientation": "h", "y": 1.12, "x": 1, "xanchor": "right"})
    _show(_base(fig, dark, 330), key)


def theme_category_stack(data: pd.DataFrame, dark: bool, key: str = "theme-category") -> None:
    table = pd.crosstab(data["Theme"], data["Category"])
    if table.empty:
        return empty_state()
    table = table.loc[table.sum(axis=1).sort_values().index]
    fig = go.Figure()
    for category in table.columns:
        fig.add_bar(x=table[category], y=table.index, name=category, orientation="h",
                    marker={"color": CATEGORY_COLORS.get(category, PALETTE["blue"]), "cornerradius": 5},
                    hovertemplate=f"<b>%{{y}}</b><br>{category}: %{{x}}<extra></extra>")
    fig.update_layout(barmode="stack", legend={"orientation": "h", "y": 1.04, "x": 1, "xanchor": "right"})
    _show(_base(fig, dark, max(420, len(table) * 28)), key)


def theme_treemap(data: pd.DataFrame, dark: bool, key: str = "theme-treemap") -> None:
    if data.empty:
        return empty_state()
    grouped = data.groupby(["Category", "Theme"], as_index=False).size().rename(columns={"size": "Problem statements"})
    fig = px.treemap(grouped, path=["Category", "Theme"], values="Problem statements", color="Category", color_discrete_map=CATEGORY_COLORS)
    fig.update_traces(marker={"line": {"width": 2, "color": "#12152f" if dark else "#ffffff"}, "cornerradius": 6}, textfont={"color": "#fff", "size": 13},
                      hovertemplate="<b>%{label}</b><br>Problem statements: %{value}<extra></extra>", root_color="rgba(0,0,0,0)")
    _show(_base(fig, dark, 400), key)


def organisation_theme_heatmap(data: pd.DataFrame, dark: bool, top: int = 12, key: str = "org-theme-heat") -> None:
    if data.empty:
        return empty_state()
    orgs = data["Organization"].value_counts().head(top).index
    subset = data[data["Organization"].isin(orgs)]
    table = pd.crosstab(subset["Organization"].str.replace(r"\s*\(.*?\)\s*$", "", regex=True).str.slice(0, 30), subset["Theme"])
    scale = [[0, "rgba(99,102,241,.06)"], [0.35, "#6366f1"], [0.7, "#8b5cf6"], [1, "#f472b6"]]
    fig = go.Figure(go.Heatmap(z=table.values, x=table.columns, y=table.index, colorscale=scale, xgap=3, ygap=3, showscale=False,
                               hovertemplate="<b>%{y}</b><br>%{x}<br>Problem statements: %{z}<extra></extra>"))
    fig.update_xaxes(showgrid=False, tickangle=-40)
    fig.update_yaxes(autorange="reversed")
    _show(_base(fig, dark, 480), key)


def keyword_chart(keywords: pd.DataFrame, dark: bool, key: str = "keywords") -> None:
    if keywords.empty:
        return empty_state("Keyword table not found. Run the analysis script.")
    top = keywords.head(15).sort_values("Frequency")
    fig = go.Figure(go.Bar(x=top["Frequency"], y=top["Keyword"], orientation="h", text=top["Frequency"], textposition="outside", cliponaxis=False,
                           marker={"color": gradient_colors(len(top), PALETTE["teal"], PALETTE["blue"]), "cornerradius": 6},
                           hovertemplate="<b>%{y}</b><br>Mentions in titles: %{x}<extra></extra>"))
    fig.update_xaxes(range=[0, top["Frequency"].max() * 1.15])
    _show(_base(fig, dark, 440), key)


def title_length_box(data: pd.DataFrame, dark: bool, key: str = "title-box") -> None:
    if data.empty:
        return empty_state()
    fig = px.box(data, x="Category", y="Title Character Count", color="Category", color_discrete_map=CATEGORY_COLORS, points="outliers")
    fig.update_layout(showlegend=False, xaxis_title=None, yaxis_title="Characters in title")
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(showgrid=True, gridcolor="rgba(139,124,255,.13)" if dark else "rgba(79,70,229,.10)")
    _show(_base(fig, dark, 330), key)
