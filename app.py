"""Interactive, theme-aware dashboard for the supplied SIH 2026 problem catalogue.

Run with:  python -m streamlit run app.py
The UI layer lives in the ``ui/`` package (design tokens, charts, components, diagrams);
this file owns state, data loading, filtering and page routing.
"""

from __future__ import annotations

from datetime import date, datetime
from html import escape
from pathlib import Path

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from ui import charts
from ui import components as ui
from ui.diagrams import architecture_spec, interactive_html, render_svg, workflow_spec
from ui.theme import PALETTE, inject_css

PROJECT_DIR = Path(__file__).resolve().parent
ANALYSIS_FILE = PROJECT_DIR / "sih_real_world_analysis.py"
OUTPUT_DIR = PROJECT_DIR / "outputs"
DATA_FILE = OUTPUT_DIR / "cleaned_sih_problem_statements.csv"

SOURCE_COLUMNS = [
    "S.No.", "Organization", "Problem Statement Title", "Category", "PS Number",
    "Submitted Idea(s) Count", "Theme", "Deadline for Idea Submission",
]
PAGES = ["Dashboard", "Analytics", "Problem explorer", "Architecture", "Data quality"]
AUTHOR = "Ayushi Shukla"

st.set_page_config(page_title="SIH 2026 | Problem Catalogue", page_icon="S", layout="wide", initial_sidebar_state="auto")


# --------------------------------------------------------------------------- state
def _query_value(name: str, default: str) -> str:
    value = st.query_params.get(name, default)
    if isinstance(value, list):
        value = value[-1] if value else default
    return str(value)


def initialize_state() -> None:
    if "dark_mode" not in st.session_state:
        st.session_state.dark_mode = _query_value("theme", "light").lower() == "dark"
    if "active_page" not in st.session_state:
        requested = _query_value("page", PAGES[0])
        st.session_state.active_page = requested if requested in PAGES else PAGES[0]
    defaults = {"filter_category": "All categories", "filter_theme": "All themes", "filter_organizations": [], "global_search": "",
                "explorer_page": 1, "explorer_size": 25}
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = list(value) if isinstance(value, list) else value


def persist_theme() -> None:
    st.query_params["theme"] = "dark" if st.session_state.dark_mode else "light"


def persist_page() -> None:
    st.query_params["page"] = st.session_state.active_page


def go_to(page: str) -> None:
    """Callback used by quick-action buttons: switch the sidebar page and keep the URL in sync."""
    st.session_state.active_page = page
    st.query_params["page"] = page


def reset_filters() -> None:
    st.session_state.filter_category = "All categories"
    st.session_state.filter_theme = "All themes"
    st.session_state.filter_organizations = []
    st.session_state.global_search = ""
    st.session_state.explorer_page = 1


def _filters_changed() -> None:
    st.session_state.explorer_page = 1


# --------------------------------------------------------------------------- data
@st.cache_data(show_spinner=False)
def load_catalogue() -> pd.DataFrame:
    if not DATA_FILE.exists():
        if not ANALYSIS_FILE.exists():
            raise FileNotFoundError(f"Analysis script not found: {ANALYSIS_FILE}")
        import sih_real_world_analysis

        sih_real_world_analysis.main()
    if not DATA_FILE.exists():
        raise FileNotFoundError("The analysis did not create the cleaned catalogue CSV.")

    data = pd.read_csv(DATA_FILE)
    required = set(SOURCE_COLUMNS) | {"Deadline Date", "Data Quality Flag", "Repeated Title Flag"}
    missing = required - set(data.columns)
    if missing:
        raise ValueError(f"Cleaned catalogue is missing required fields: {', '.join(sorted(missing))}")
    data["Deadline Date"] = pd.to_datetime(data["Deadline Date"], errors="coerce")
    for column in ["S.No.", "PS Sequence", "Ideas Submitted", "Idea Submission Capacity", "Title Character Count", "Title Word Count"]:
        if column in data:
            data[column] = pd.to_numeric(data[column], errors="coerce")
    return data


@st.cache_data(show_spinner=False)
def read_output(name: str) -> pd.DataFrame:
    path = OUTPUT_DIR / name
    return pd.read_csv(path) if path.exists() else pd.DataFrame()


def quality_signals(data: pd.DataFrame) -> dict[str, int]:
    return {
        "missing_cells": int(data[SOURCE_COLUMNS].isna().sum().sum()),
        "duplicate_ps": int(data["PS Number"].duplicated().sum()),
        "duplicate_serial": int(data["S.No."].duplicated().sum()),
        "parse_flags": int(data["Data Quality Flag"].fillna(False).astype(bool).sum()),
        "repeated_titles": int(data["Repeated Title Flag"].fillna(False).astype(bool).sum()),
    }


def deadline_label(data: pd.DataFrame) -> str:
    values = data["Deadline for Idea Submission"].dropna().astype(str).unique()
    return values[0] if len(values) == 1 else "Multiple dates" if len(values) else "Not listed"


def apply_filters(data: pd.DataFrame, search: str) -> pd.DataFrame:
    subset = data
    if st.session_state.filter_category != "All categories":
        subset = subset.loc[subset["Category"].eq(st.session_state.filter_category)]
    if st.session_state.filter_theme != "All themes":
        subset = subset.loc[subset["Theme"].eq(st.session_state.filter_theme)]
    if st.session_state.filter_organizations:
        subset = subset.loc[subset["Organization"].isin(st.session_state.filter_organizations)]
    query = search.strip()
    if query:
        searchable = subset[["Problem Statement Title", "PS Number", "Organization"]].fillna("").astype(str)
        matches = searchable.apply(lambda column: column.str.contains(query, case=False, regex=False))
        subset = subset.loc[matches.any(axis=1)]
    return subset.copy()


def short_org(name: str) -> str:
    return name.split("(")[-1].rstrip(")") if "(" in name and len(name) > 34 else name


# --------------------------------------------------------------------------- shell
def render_sidebar(data: pd.DataFrame) -> str:
    with st.sidebar:
        st.markdown('<div class="sih-brand"><div class="sih-mark">SIH</div><div class="sih-brand-copy"><span>Smart India Hackathon</span><strong>2026 portfolio</strong></div></div>', unsafe_allow_html=True)
        st.markdown('<div class="sidebar-label">Workspace</div>', unsafe_allow_html=True)
        page = st.radio("Workspace navigation", PAGES, label_visibility="collapsed", key="active_page", on_change=persist_page)
        st.markdown('<div class="sidebar-label">Catalogue filters</div>', unsafe_allow_html=True)
        st.selectbox("Solution category", ["All categories", *sorted(data["Category"].dropna().unique())], key="filter_category", on_change=_filters_changed)
        st.selectbox("Theme", ["All themes", *sorted(data["Theme"].dropna().unique())], key="filter_theme", on_change=_filters_changed)
        st.multiselect("Organisation", sorted(data["Organization"].dropna().unique()), key="filter_organizations", placeholder="All organisations", on_change=_filters_changed)
        st.button("Reset filters", icon=":material/filter_alt_off:", type="secondary", width="stretch", on_click=reset_filters)
        st.markdown('<div class="sidebar-label">Source snapshot</div>', unsafe_allow_html=True)
        deadline = deadline_label(data)
        closed = data["Deadline Date"].dropna().max() < pd.Timestamp(date.today()) if data["Deadline Date"].notna().any() else False
        st.markdown(f'<span class="source-pill">Deadline · {escape(deadline)}</span> ' + (ui.pill("Window closed", "warn") if closed else ui.pill("Open", "ok")), unsafe_allow_html=True)
        st.caption("The workbook holds a single deadline value, so a date-range filter would not change any result.")
    return page


def render_topbar(data: pd.DataFrame, signals: dict[str, int]) -> str:
    search_col, alerts_col, source_col, profile_col, theme_col = st.columns([3.2, 1.35, 1.25, 1.35, 1.1], gap="small", vertical_alignment="center")
    with search_col:
        st.text_input("Search the catalogue", placeholder="Search title, PS number, organisation", key="global_search", label_visibility="collapsed", on_change=_filters_changed)
    alert_count = sum(signals[key] > 0 for key in ["missing_cells", "duplicate_ps", "duplicate_serial", "parse_flags"])
    notices = alert_count + (1 if signals["repeated_titles"] else 0)
    with alerts_col:
        with st.popover(f"Alerts · {notices}", icon=":material/notifications:", help="Signals calculated from the supplied workbook", width="stretch"):
            st.markdown("### Notifications")
            if alert_count:
                st.warning(f"{alert_count} structural check(s) need review.")
            else:
                st.success("No missing fields, duplicate identifiers or parse flags detected.")
            if signals["repeated_titles"]:
                st.info(f"{signals['repeated_titles']} records share a title with another record. This can be legitimate; review the PS context.")
            deadline = deadline_label(data)
            st.caption(f"Snapshot fields are uniform: deadline {deadline}, idea count {data['Submitted Idea(s) Count'].dropna().astype(str).unique()[0] if data['Submitted Idea(s) Count'].nunique() == 1 else 'varies'}.")
            st.button("Open data quality", icon=":material/arrow_forward:", on_click=go_to, args=("Data quality",), key="alerts_open_quality", width="stretch")
    with source_col:
        with st.popover("Source", icon=":material/database:", help="Workbook and dataset details", width="stretch"):
            st.markdown("### Source details")
            st.write("**Workbook**  ", "SIH_2026_Problem_Statements.xlsx")
            st.write("**Worksheet**  ", "Problem Statements")
            st.write("**Records**  ", f"{len(data):,}")
            st.write("**Source fields**  ", f"{len(SOURCE_COLUMNS)}")
            st.caption("Every metric and chart is computed from this catalogue.")
    with profile_col:
        with st.popover("Profile", icon=":material/account_circle:", help="Project author and actions", width="stretch"):
            st.markdown(f"### {AUTHOR}")
            st.caption("Author · SIH 2026 catalogue analysis")
            st.button("Reset all filters", icon=":material/filter_alt_off:", on_click=reset_filters, key="profile_reset", width="stretch")
            st.download_button("Download cleaned CSV", data=data.to_csv(index=False).encode("utf-8"), file_name="cleaned_sih_problem_statements.csv",
                               mime="text/csv", icon=":material/download:", key="profile_download", width="stretch")
    with theme_col:
        st.toggle("Dark", key="dark_mode", on_change=persist_theme, help="Saved in this browser and restored on refresh.")
    return st.session_state.global_search


# --------------------------------------------------------------------------- pages
def section(title: str, note: str | None = None) -> None:
    st.subheader(title)
    if note:
        st.caption(note)


def render_dashboard(data: pd.DataFrame, full: pd.DataFrame, dark: bool) -> None:
    n_orgs, n_themes = data["Organization"].nunique(), data["Theme"].nunique()
    ui.hero(
        f"Welcome back, {AUTHOR.split()[0]}",
        "Explore challenge coverage, sponsor activity and the software/hardware mix across the official SIH 2026 problem catalogue.",
        [f"{len(data):,} problem statements", f"{n_orgs} organisations", f"{n_themes} themes", f"Deadline {deadline_label(full)}"],
    )
    theme_counts = data["Theme"].value_counts()
    top_org = data["Organization"].value_counts()
    software_share = 100 * data["Category"].eq("Software").mean()
    ui.kpi_cards([
        {"label": "Problem statements", "value": f"{len(data):,}", "count": len(data), "icon": "file", "grad": "linear-gradient(135deg,#3b82f6,#6366f1)",
         "shadow": "rgba(59,130,246,.38)", "sub": f"of {len(full):,} in the catalogue"},
        {"label": "Organisations", "value": f"{n_orgs}", "count": n_orgs, "icon": "building", "grad": "linear-gradient(135deg,#6366f1,#8b5cf6)",
         "shadow": "rgba(99,102,241,.38)", "sub": f"Top: {short_org(top_org.index[0])} ({int(top_org.iloc[0])})"},
        {"label": "Themes", "value": f"{n_themes}", "count": n_themes, "icon": "layers", "grad": "linear-gradient(135deg,#06b6d4,#3b82f6)",
         "shadow": "rgba(6,182,212,.36)", "sub": f"Largest: {theme_counts.index[0]} ({int(theme_counts.iloc[0])})"},
        {"label": "Software share", "value": f"{software_share:.1f}%", "count": f"{software_share:.1f}", "dec": 1, "suffix": "%", "icon": "cpu",
         "grad": "linear-gradient(135deg,#8b5cf6,#f472b6)", "shadow": "rgba(139,92,246,.38)", "sub": f"{int(data['Category'].eq('Hardware').sum())} hardware statements"},
    ])
    st.markdown(f'<p class="section-note">Showing {len(data):,} of {len(full):,} records after current filters and search.</p>', unsafe_allow_html=True)

    first, second = st.columns([1.45, 1], gap="medium")
    with first, st.container(border=True):
        section("Theme coverage", "Problem statements per theme")
        charts.theme_chart(data, dark)
    with second:
        with st.container(border=True):
            section("Solution mix", "Software vs hardware")
            charts.category_donut(data, dark)
        with st.container(border=True):
            section("Quick actions")
            st.button("Open analytics", icon=":material/insights:", on_click=go_to, args=("Analytics",), key="qa_analytics", width="stretch", type="primary")
            st.button("Browse problem statements", icon=":material/travel_explore:", on_click=go_to, args=("Problem explorer",), key="qa_explorer", width="stretch")
            st.button("View architecture", icon=":material/account_tree:", on_click=go_to, args=("Architecture",), key="qa_arch", width="stretch")
            st.download_button("Download filtered CSV", data=data.to_csv(index=False).encode("utf-8"), file_name="sih_2026_filtered_problem_statements.csv",
                               mime="text/csv", icon=":material/download:", key="qa_download", width="stretch")

    left, mid, right = st.columns([1.2, 1, 1], gap="medium")
    with left, st.container(border=True):
        section("Leading sponsors", "Organisations by problem statements")
        charts.organisation_chart(data, dark, top=8, key="dash-org")
    with mid:
        with st.container(border=True):
            section("Catalogue health", "Calculated from the source fields")
            fields = data[SOURCE_COLUMNS]
            completeness = 100 * (1 - fields.isna().sum().sum() / fields.size) if fields.size else 0
            unique_titles = 100 * (1 - data["Repeated Title Flag"].fillna(False).astype(bool).mean()) if len(data) else 0
            ui.progress_rows([
                ("Field completeness", completeness, f"{completeness:.1f}%", "var(--grad-fresh)"),
                ("Unique PS numbers", 100 * data["PS Number"].nunique() / max(len(data), 1), f"{data['PS Number'].nunique()} of {len(data)}", "var(--grad-primary)"),
                ("Distinct titles", unique_titles, f"{unique_titles:.1f}%", "var(--grad-warm)"),
                ("Ideas submitted vs capacity", 100 * data["Ideas Submitted"].sum() / max(data["Idea Submission Capacity"].sum(), 1),
                 f"{int(data['Ideas Submitted'].sum())} / {int(data['Idea Submission Capacity'].sum()):,}", "var(--grad-cool)"),
            ])
        with st.container(border=True):
            section("Pipeline activity", "When each output was last generated")
            ui.timeline(pipeline_events())
    with right, st.container(border=True):
        section("Catalogue preview", "First records by serial number")
        preview = data.sort_values("S.No.").head(6)
        ui.record_list([
            (str(r["PS Number"])[-3:], r["Problem Statement Title"][:78] + ("…" if len(r["Problem Statement Title"]) > 78 else ""), f"{r['PS Number']} · {short_org(r['Organization'])}",
             "var(--grad-primary)" if r["Category"] == "Software" else "var(--grad-warm)") for _, r in preview.iterrows()
        ])
        st.button("See all in explorer", icon=":material/arrow_forward:", on_click=go_to, args=("Problem explorer",), key="preview_more", width="stretch")
    st.caption("The source has one deadline value and uniform 0/500 idea counts, so it cannot support time trends or engagement comparisons.")


def pipeline_events() -> list[tuple[str, str, str]]:
    files = [
        ("cleaned_sih_problem_statements.csv", "Cleaned catalogue exported", PALETTE["blue"]),
        ("data_quality_summary.csv", "Data-quality profile written", PALETTE["teal"]),
        ("keyword_frequency.csv", "Title keywords extracted", PALETTE["violet"]),
        ("analysis_report.md", "Analysis report generated", PALETTE["pink"]),
    ]
    events = []
    for name, label, colour in files:
        path = OUTPUT_DIR / name
        if path.exists():
            events.append((path.stat().st_mtime, label, name, colour))
    events.sort(reverse=True)
    return [(label, f"{name} · {datetime.fromtimestamp(ts).strftime('%d %b %Y, %H:%M')}", colour) for ts, label, name, colour in events]


def render_analytics(data: pd.DataFrame, dark: bool) -> None:
    ui.page_header("Analytics", "Catalogue analytics", "Interactive views of the filtered catalogue. Hover any mark for exact counts.")
    st.markdown(f'<p class="section-note">{len(data):,} records in view.</p>', unsafe_allow_html=True)
    themes_tab, org_tab, title_tab = st.tabs(["Themes & categories", "Organisations", "Titles & keywords"])
    with themes_tab:
        a, b = st.columns([1.1, 1], gap="medium")
        with a, st.container(border=True):
            section("Software / hardware mix by theme")
            charts.theme_category_stack(data, dark)
        with b, st.container(border=True):
            section("Theme treemap", "Area is proportional to problem statements")
            charts.theme_treemap(data, dark)
    with org_tab:
        with st.container(border=True):
            section("Organisation × theme", "Darker cells hold more problem statements (top 12 organisations)")
            charts.organisation_theme_heatmap(data, dark)
        with st.container(border=True):
            section("Top organisations")
            charts.organisation_chart(data, dark, top=15, key="analytics-org")
    with title_tab:
        a, b = st.columns(2, gap="medium")
        with a, st.container(border=True):
            section("Title length distribution", "Words in the official problem title")
            charts.title_distribution(data, dark)
        with b, st.container(border=True):
            section("Title length by category", "Characters per title")
            charts.title_length_box(data, dark)
        with st.container(border=True):
            section("Most frequent title keywords", "Common English words and the recurring 'Student Innovation' prefix are excluded")
            from sih_real_world_analysis import title_keywords

            counts = title_keywords(data["Problem Statement Title"]).most_common(30)
            charts.keyword_chart(pd.DataFrame(counts, columns=["Keyword", "Frequency"]), dark)
        st.caption("Title signals support triage only; read the full official brief before choosing a challenge.")


@st.dialog("Problem statement", width="large")
def record_dialog(row: pd.Series) -> None:
    st.markdown(f"#### {row['Problem Statement Title']}")
    st.markdown(
        ui.pill(row["Category"], "info" if row["Category"] == "Software" else "warn") + " " + ui.pill(row["Theme"], "ok"),
        unsafe_allow_html=True,
    )
    st.write("**Organisation**", row["Organization"])
    c1, c2, c3 = st.columns(3)
    c1.write("**PS number**")
    c1.code(row["PS Number"], language=None)
    c2.write("**Idea count**")
    c2.write(row["Submitted Idea(s) Count"])
    c3.write("**Deadline**")
    c3.write(row["Deadline for Idea Submission"])
    st.caption("Read the full official brief and validate the PS number before selecting this challenge.")


def render_explorer(data: pd.DataFrame, full: pd.DataFrame) -> None:
    ui.page_header("Problem explorer", "Problem explorer", "Search with the top bar, filter in the sidebar, select a row for details and export the matching records.")
    if data.empty:
        charts.empty_state("No problem statements match the current search and filters.")
        st.button("Clear search and filters", icon=":material/filter_alt_off:", on_click=reset_filters)
        return
    columns = ["PS Number", "Problem Statement Title", "Organization", "Category", "Theme", "Submitted Idea(s) Count", "Deadline for Idea Submission"]
    visible = data.sort_values(["S.No.", "PS Number"])[columns].reset_index(drop=True)
    with st.container(border=True):
        top_a, top_b, top_c = st.columns([1, 1, 3], vertical_alignment="center")
        size = top_a.selectbox("Rows per page", [10, 25, 50, 100], key="explorer_size", on_change=_filters_changed)
        pages = max(1, -(-len(visible) // size))
        st.session_state.explorer_page = min(max(1, st.session_state.explorer_page), pages)
        top_b.number_input("Page", min_value=1, max_value=pages, key="explorer_page", step=1)
        start = (st.session_state.explorer_page - 1) * size
        chunk = visible.iloc[start:start + size]
        top_c.markdown(f'<p class="section-note" style="margin:0">{start + 1:,}–{start + len(chunk):,} of {len(visible):,} matching · {len(full):,} in the catalogue · page {st.session_state.explorer_page} of {pages}</p>', unsafe_allow_html=True)
        event = st.dataframe(chunk, hide_index=True, width="stretch", height=min(570, 38 + 35 * len(chunk)), on_select="rerun", selection_mode="single-row", key=f"explorer_table_{abs(hash(tuple(chunk['PS Number'])))}")
        st.download_button("Download filtered catalogue", data=visible.to_csv(index=False).encode("utf-8"), file_name="sih_2026_filtered_problem_statements.csv",
                           mime="text/csv", icon=":material/download:", type="primary")
    selected = event.selection.rows if event and event.selection else []
    if selected:
        row = chunk.iloc[selected[0]]
        # Open the modal once per selection; later reruns (filters, theme) must not re-open it.
        if st.session_state.get("_dialog_for") != row["PS Number"]:
            st.session_state["_dialog_for"] = row["PS Number"]
            record_dialog(row)
    else:
        st.session_state.pop("_dialog_for", None)


def render_architecture(full: pd.DataFrame, dark: bool) -> None:
    ui.page_header("Architecture", "How this project works", "Every box is a real file, function or output in this repository. Scroll to zoom, drag to pan, hover for details.")
    n_figures = len(list((OUTPUT_DIR / "figures").glob("*.png"))) if (OUTPUT_DIR / "figures").exists() else 0
    arch_tab, flow_tab = st.tabs(["System architecture", "Pipeline workflow"])
    with arch_tab, st.container(border=True):
        nodes, edges, size = architecture_spec(len(full), len(SOURCE_COLUMNS), n_figures, len(PAGES))
        components.html(interactive_html(render_svg(nodes, edges, size, dark), dark, 560), height=566)
    with flow_tab, st.container(border=True):
        nodes, edges, size = workflow_spec(len(full), n_figures, len(PAGES))
        components.html(interactive_html(render_svg(nodes, edges, size, dark), dark, 560), height=566)
    with st.container(border=True):
        section("Repository map")
        st.markdown(
            "| Path | Role |\n|---|---|\n"
            "| `SIH_2026_Problem_Statements.xlsx` | Official catalogue (source of truth) |\n"
            "| `sih_real_world_analysis.py` | Validation, cleaning, EDA, exports |\n"
            "| `outputs/` | Cleaned CSV, summary tables, report, figures |\n"
            "| `app.py` | Streamlit entry point: state, data loading, filters, routing |\n"
            "| `ui/` | Design tokens, Plotly charts, components, SVG diagrams |\n"
            "| `tools/` | Asset and screenshot generators for the README |"
        )


def render_data_quality(data: pd.DataFrame, signals: dict[str, int]) -> None:
    ui.page_header("Data quality", "Data quality", "Review missing values, identifiers, parsing checks, title repeats and the limits of this snapshot.")
    cards = st.columns(4, gap="medium")
    cards[0].metric("Missing source cells", f"{signals['missing_cells']:,}")
    cards[1].metric("Duplicate PS numbers", f"{signals['duplicate_ps']:,}")
    cards[2].metric("Parse-flagged records", f"{signals['parse_flags']:,}")
    cards[3].metric("Repeated-title records", f"{signals['repeated_titles']:,}")
    quality, outliers, anomalies = read_output("data_quality_summary.csv"), read_output("outlier_analysis.csv"), read_output("anomaly_detection_summary.csv")
    if quality.empty or outliers.empty or anomalies.empty:
        st.info("Run the analysis script to generate detailed quality summaries.")
        return
    left, right = st.columns([1.1, .9], gap="medium")
    with left, st.container(border=True):
        section("Source field profile")
        st.dataframe(quality, hide_index=True, width="stretch")
    with right, st.container(border=True):
        section("Catalogue review cues")
        st.dataframe(anomalies, hide_index=True, width="stretch")
    with st.container(border=True):
        section("Outlier checks")
        st.dataframe(outliers, hide_index=True, width="stretch")
    repeated = data.loc[data["Repeated Title Flag"].fillna(False).astype(bool), ["PS Number", "Problem Statement Title", "Organization", "Category", "Theme"]]
    if not repeated.empty:
        with st.expander(f"Inspect {len(repeated):,} repeated-title records"):
            st.dataframe(repeated.sort_values(["Problem Statement Title", "PS Number"]), hide_index=True, width="stretch")
    st.info("All records share the same listed deadline and 0/500 submitted/capacity value. They are snapshot fields, not a time series or engagement measure.")


# --------------------------------------------------------------------------- main
def main() -> None:
    initialize_state()
    dark = bool(st.session_state.dark_mode)
    inject_css(dark)

    placeholder = st.empty()
    if "_loaded" not in st.session_state:
        placeholder.markdown(ui.skeleton(), unsafe_allow_html=True)
    try:
        catalogue = load_catalogue()
    except (FileNotFoundError, ImportError, ValueError) as error:
        placeholder.empty()
        st.error(f"Could not load the SIH catalogue: {error}")
        st.code("python -m pip install -r requirements.txt\npython sih_real_world_analysis.py\npython -m streamlit run app.py")
        st.stop()
    st.session_state["_loaded"] = True
    placeholder.empty()

    signals = quality_signals(catalogue)
    page = render_sidebar(catalogue)
    search = render_topbar(catalogue, signals)
    filtered = apply_filters(catalogue, search)
    ui.bridge(dark)

    if filtered.empty and page not in {"Problem explorer", "Architecture", "Data quality"}:
        charts.empty_state("No problem statements match the current filters. Reset the filters or search for another term.")
        st.button("Clear search and filters", icon=":material/filter_alt_off:", on_click=reset_filters)
        return

    if page == "Dashboard":
        render_dashboard(filtered, catalogue, dark)
    elif page == "Analytics":
        render_analytics(filtered, dark)
    elif page == "Problem explorer":
        render_explorer(filtered, catalogue)
    elif page == "Architecture":
        render_architecture(catalogue, dark)
    else:
        render_data_quality(catalogue, signals)

    st.divider()
    st.caption("Source: SIH_2026_Problem_Statements.xlsx · Problem Statements worksheet · Read the full official brief before selecting a challenge.")


if __name__ == "__main__":
    main()
