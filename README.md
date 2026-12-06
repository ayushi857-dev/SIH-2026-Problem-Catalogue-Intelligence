<div align="center">

<img src="docs/banner.svg" alt="SIH 2026 Problem Catalogue Intelligence Dashboard" width="100%"/>

<br/>

**Turn the official SIH 2026 problem catalogue into a clear, searchable and reproducible portfolio map.**

<br/>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Charts-6366F1?style=for-the-badge&logo=plotly&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-Analysis-8B5CF6?style=for-the-badge&logo=pandas&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-Figures-06B6D4?style=for-the-badge)
![Light & Dark](https://img.shields.io/badge/Theme-Light%20%2B%20Dark-14B8A6?style=for-the-badge)

<br/>

<img src="docs/screenshots/dashboard.png" alt="Dashboard preview" width="92%"/>

</div>

---

## ✨ Overview

This project analyses the supplied `SIH_2026_Problem_Statements.xlsx` workbook. The workbook is the official SIH problem-statement **catalogue** — not a sensor, transaction or survey dataset — so the analysis measures the competition's *demand landscape*: themes, sponsoring organisations, software/hardware mix, title-derived focus areas, cataloguing patterns and data quality.

It ships as two independent layers:

| Layer | What it is | Entry point |
|---|---|---|
| **Analysis pipeline** | Reproducible Python script: validation, cleaning, EDA, statistics, CSV/Markdown/PNG exports | `sih_real_world_analysis.py` |
| **Interactive dashboard** | Premium Streamlit app over the same outputs, light + dark themes | `app.py` |

## 🎨 Features

- **Dashboard** – animated hero, count-up KPI cards, theme coverage, software/hardware donut, sponsor ranking, catalogue-health progress bars, pipeline activity timeline, catalogue preview and quick actions.
- **Analytics** – stacked theme × category chart, treemap, organisation × theme heatmap, title-length distribution and box plot, live title-keyword ranking. All charts follow the active filters and theme.
- **Problem explorer** – global search (title, PS number, organisation), sidebar filters, pagination, row-detail modal, and CSV export of the matching records.
- **Architecture** – interactive SVG diagrams (pan, zoom, hover tooltips) generated from the project's real structure.
- **Data quality** – missing values, duplicate identifiers, parse flags, repeated titles and IQR outlier checks.
- **Design system** – coordinated blue / indigo / violet / cyan / teal / pink palette, glass surfaces, gradient borders, animated floating background and cursor glow, skeleton loading, `prefers-reduced-motion` support.
- **Theme persistence** – the theme lives in the URL (`?theme=dark`) and in `localStorage`, and is restored on the next visit.

## 🖼️ Screenshots

All screenshots are captured from the running app by [`tools/capture_screenshots.py`](tools/capture_screenshots.py).

| Light mode | Dark mode |
|:---:|:---:|
| <img src="docs/screenshots/light-mode.png" alt="Light mode dashboard"/> | <img src="docs/screenshots/dark-mode.png" alt="Dark mode dashboard"/> |
| **Analytics (light)** | **Analytics (dark)** |
| <img src="docs/screenshots/analytics.png" alt="Analytics page, light"/> | <img src="docs/screenshots/analytics-dark.png" alt="Analytics page, dark"/> |
| **Problem explorer** | **Data quality** |
| <img src="docs/screenshots/explorer.png" alt="Problem explorer"/> | <img src="docs/screenshots/data-quality.png" alt="Data quality page"/> |

## 🏗️ Architecture

<img src="docs/architecture.svg" alt="System architecture diagram" width="100%"/>

The Streamlit app reads the cleaned CSV produced by the pipeline. If that file is missing on first launch, `app.py` runs the pipeline itself.

## 🔄 Workflow

<img src="docs/workflow.svg" alt="Pipeline workflow diagram" width="100%"/>

## 📁 Project structure

```text
.
├── app.py                              # Streamlit entry point: state, loading, filters, pages
├── sih_real_world_analysis.py          # Reproducible analysis pipeline
├── SIH_2026_Problem_Statements.xlsx    # Official catalogue (source data)
├── ui/
│   ├── theme.py                        # Design tokens + global CSS (light / dark)
│   ├── charts.py                       # Plotly chart builders
│   ├── components.py                   # Hero, KPI cards, timeline, JS bridge
│   ├── diagrams.py                     # SVG architecture / workflow renderer
│   └── icons.py                        # Inline SVG icon set
├── tools/
│   ├── build_assets.py                 # Generates docs/*.svg from real project data
│   └── capture_screenshots.py          # Captures docs/screenshots/*.png
├── outputs/                            # Generated: cleaned CSV, summary tables, report, figures/
├── docs/                               # Banner, diagrams, screenshots
├── requirements.txt
└── requirements-dev.txt                # Only needed for tools/capture_screenshots.py
```

## 🧰 Technology stack

| Area | Tools |
|---|---|
| Language | Python 3.10+ |
| Data | pandas, NumPy, openpyxl |
| Static figures | matplotlib, seaborn |
| Dashboard | Streamlit, Plotly |
| UI layer | Custom CSS design system, inline SVG, a small JS bridge (theme persistence, counters) |

## 🚀 Installation

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>

python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1      macOS/Linux: source .venv/bin/activate

python -m pip install -r requirements.txt
python sih_real_world_analysis.py      # writes outputs/
python -m streamlit run app.py         # opens the dashboard
```

Run all commands from the same activated environment, from the project root. The dashboard creates `outputs/` on first launch if it does not exist yet. The analysis script also contains `# %%` cell markers, so it can be run cell by cell in VS Code or Jupyter.

## ⚙️ Configuration

There are no secrets or environment variables. The only inputs are:

| Item | Default | Notes |
|---|---|---|
| Workbook | `SIH_2026_Problem_Statements.xlsx` in the project root | Must contain a `Problem Statements` worksheet with the 8 expected columns |
| Theme | `light` | Override with `?theme=dark`; the choice is also saved in the browser |
| Start page | `Dashboard` | Override with `?page=Analytics` (`Dashboard`, `Analytics`, `Problem explorer`, `Architecture`, `Data quality`) |
| Port | `8501` | `python -m streamlit run app.py --server.port 8600` |

## 📡 Outputs reference

This project has no HTTP API. Its interface is the set of files written to `outputs/` by the pipeline.

| File | Contents |
|---|---|
| `cleaned_sih_problem_statements.csv` | Cleaned catalogue plus derived fields (deadline date, PS sequence, idea count / capacity, title length, quality flags) |
| `kpis.csv` | Headline KPIs |
| `data_quality_summary.csv` | Per-column dtype, missing counts and unique values |
| `anomaly_detection_summary.csv`, `outlier_analysis.csv` | Duplicate, repeated-title and IQR checks |
| `theme_category_crosstab.csv`, `keyword_frequency.csv`, `category_title_statistics.csv` | Summary tables |
| `analysis_report.md` | Data-backed Markdown report |
| `figures/` | Static matplotlib / seaborn charts |

## ⚠️ Analytical limitations

- Every supplied record has the same deadline and the same `0/500` submitted/capacity value. The project reports this but makes no claim about trends, engagement or capacity differences.
- `S.No.` and the numeric part of `PS Number` are identifiers; their correlation is diagnostic only.
- Keyword signals come only from problem titles. They help with routing and portfolio planning, not as a replacement for the full challenge brief.

## 🗺️ Roadmap

- [ ] Add full problem briefs once available, to move beyond title-derived signals
- [ ] Automated tests for the pipeline's cleaning and validation functions
- [ ] Optional multi-year comparison if earlier SIH catalogues are supplied

## 👩‍💻 Author

**Ayushi Shukla** — AI & ML intern. Questions and suggestions are welcome through GitHub Issues on this repository.

## 🤝 Contributing

1. Fork the repository and create a branch: `git checkout -b feature/your-change`
2. Keep analysis changes reproducible and label every derived field
3. Run `python sih_real_world_analysis.py` and the app, and check both themes
4. Open a pull request describing the change and, for UI changes, include screenshots

Regenerate README assets after UI changes: `python tools/build_assets.py` and `python tools/capture_screenshots.py`.
