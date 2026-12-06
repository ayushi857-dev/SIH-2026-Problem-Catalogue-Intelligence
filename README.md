
<div align="center">

<img src="docs/banner.svg" alt="SIH 2026 Problem Catalogue Intelligence Dashboard" width="100%"/>

<br/>

# Smart India Hackathon 2026
### Problem Catalogue Intelligence Dashboard

**Transforming the official Smart India Hackathon 2026 problem catalogue into a searchable, analytical and reproducible portfolio intelligence platform.**

<br/>

<a href="https://sih-2026-catalogue.streamlit.app/?theme=dark">
<img src="https://img.shields.io/badge/EXPLORE%20LIVE%20DASHBOARD-6366F1?style=for-the-badge&logo=streamlit&logoColor=white" alt="Explore Live Dashboard"/>
</a>

<br/><br/>
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-6366F1?style=for-the-badge&logo=plotly&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-8B5CF6?style=for-the-badge&logo=pandas&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-Visualisation-06B6D4?style=for-the-badge)
![Themes](https://img.shields.io/badge/UI-Light%20%26%20Dark-14B8A6?style=for-the-badge)

<br/>

<img src="docs/screenshots/dashboard.png" alt="SIH 2026 Intelligence Dashboard Preview" width="94%"/>

<br/>

**A data-driven approach to understanding the SIH 2026 problem landscape.**

</div>

---

## 01. Project Overview

The **SIH 2026 Problem Catalogue Intelligence Dashboard** is a Python-based data analysis and interactive visualisation project built around the supplied `SIH_2026_Problem_Statements.xlsx` workbook.

Rather than treating the workbook as a conventional sensor, transaction or survey dataset, this project analyses it as a competition problem catalogue.

It explores the competition's demand landscape through:

- Problem-statement themes and categories.
- Sponsoring organisations and their focus areas.
- Software versus hardware problem distribution.
- Title-derived technical keywords and focus areas.
- Catalogue patterns and structural characteristics.
- Data completeness, consistency and quality.

The project is organised into two independent but connected layers:

| Layer | Description | Entry Point |
|:---|:---|:---|
| **Analysis Pipeline** | Reproducible data validation, cleaning, EDA, statistics and report generation | `sih_real_world_analysis.py` |
| **Interactive Dashboard** | Streamlit-powered intelligence dashboard with interactive charts, filters and light/dark themes | `app.py` |

The same underlying analysis outputs power both layers, ensuring consistency between static reports and interactive exploration.

---

## 02. Platform Capabilities

### Dashboard Experience

- Animated hero section with premium visual design.
- Count-up KPI cards.
- Theme coverage and software/hardware distribution.
- Sponsoring organisation rankings.
- Catalogue health indicators and progress bars.
- Pipeline activity timeline.
- Catalogue preview and quick actions.

### Interactive Analytics

- Stacked theme × category visualisation.
- Interactive treemap.
- Organisation × theme heatmap.
- Problem title-length distribution and box plot.
- Dynamic title-keyword ranking.
- Filter-responsive Plotly charts.

### Problem Explorer

- Global search across problem titles, PS numbers and organisations.
- Sidebar filtering and pagination.
- Individual problem detail modal.
- CSV export of matching records.

### Architecture Visualisation

- Interactive SVG architecture diagrams.
- Pan and zoom functionality.
- Hover tooltips.
- Diagrams generated from the actual project structure.

### Data Quality Intelligence

- Missing-value analysis.
- Duplicate identifier detection.
- Parsing and validation flags.
- Repeated-title detection.
- IQR-based outlier checks.

### Premium UI System

- Coordinated blue, indigo, violet, cyan, teal and pink palette.
- Glassmorphism-inspired surfaces.
- Gradient borders and animated backgrounds.
- Floating background elements and cursor glow.
- Skeleton loading states.
- `prefers-reduced-motion` accessibility support.
- Persistent light and dark theme selection.

### Theme Persistence

The dashboard supports both light and dark themes.

Theme preferences are maintained through:

- URL parameters (`?theme=dark`).
- Browser `localStorage`.
- Automatic theme restoration on subsequent visits.

---

## 03. Application Preview

<div align="center">

### Dashboard — Light & Dark

</div>

| Light Mode | Dark Mode |
|:---:|:---:|
| <img src="docs/screenshots/light-mode.png" alt="Dashboard Light Mode" width="100%"/> | <img src="docs/screenshots/dark-mode.png" alt="Dashboard Dark Mode" width="100%"/> |

<div align="center">

### Analytics — Interactive Intelligence

</div>

| Analytics — Light | Analytics — Dark |
|:---:|:---:|
| <img src="docs/screenshots/analytics.png" alt="Analytics Light Mode" width="100%"/> | <img src="docs/screenshots/analytics-dark.png" alt="Analytics Dark Mode" width="100%"/> |

<div align="center">

### Problem Exploration & Data Quality

</div>

| Problem Explorer | Data Quality |
|:---:|:---:|
| <img src="docs/screenshots/explorer.png" alt="Problem Explorer" width="100%"/> | <img src="docs/screenshots/data-quality.png" alt="Data Quality Dashboard" width="100%"/> |

---

## 04. System Architecture

The application follows a modular architecture that separates data processing, visualisation, UI components and dashboard execution.

<div align="center">

<img src="docs/architecture.svg" alt="SIH 2026 System Architecture" width="100%"/>

</div>

### Architecture Design

| Component | Responsibility |
|:---|:---|
| Source Workbook | Original SIH problem catalogue |
| Analysis Pipeline | Validation, cleaning, feature engineering and EDA |
| Outputs Layer | Processed datasets, summaries, reports and figures |
| UI Components | Reusable dashboard elements and visual components |
| Chart Engine | Interactive Plotly visualisations |
| Streamlit Application | Dashboard rendering, filtering and navigation |

The Streamlit application reads the cleaned CSV generated by the analysis pipeline. If the file is unavailable during the first launch, `app.py` automatically executes the pipeline.

---

## 05. Data Processing Workflow

The project follows a reproducible workflow, starting with the original Excel workbook and ending with interactive visualisation and exportable analytical outputs.

<div align="center">

<img src="docs/workflow.svg" alt="SIH 2026 Data Analysis Workflow" width="100%"/>

</div>

### Workflow Stages

1. **Data Ingestion** — Load the supplied Excel workbook.
2. **Data Validation** — Verify expected columns and inspect catalogue structure.
3. **Data Cleaning** — Handle missing values, inconsistent formats and identifiers.
4. **Feature Engineering** — Extract dates, PS sequences, title lengths and keyword signals.
5. **Exploratory Analysis** — Study themes, categories, organisations and distributions.
6. **Data Quality Assessment** — Identify duplicates, anomalies and outliers.
7. **Output Generation** — Export CSV files, reports and static figures.
8. **Dashboard Rendering** — Present the results through an interactive Streamlit interface.

---

## 06. Repository Structure

```text
SIH-2026-Intelligence-Dashboard/
│
├── app.py
├── sih_real_world_analysis.py
├── SIH_2026_Problem_Statements.xlsx
│
├── ui/
│   ├── theme.py
│   ├── charts.py
│   ├── components.py
│   ├── diagrams.py
│   └── icons.py
│
├── tools/
│   ├── build_assets.py
│   └── capture_screenshots.py
│
├── outputs/
│   ├── cleaned_sih_problem_statements.csv
│   ├── kpis.csv
│   ├── analysis_report.md
│   └── figures/
│
├── docs/
│   ├── banner.svg
│   ├── architecture.svg
│   ├── workflow.svg
│   └── screenshots/
│       ├── dashboard.png
│       ├── light-mode.png
│       ├── dark-mode.png
│       ├── analytics.png
│       ├── analytics-dark.png
│       ├── explorer.png
│       └── data-quality.png
│
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

<sub>Note: `outputs/` contains generated analysis artefacts. The tree above highlights representative outputs rather than every generated file.</sub>

---

## 07. Technology Stack

The platform combines Python-based data processing with interactive web visualisation.

| Category | Technologies |
|:---|:---|
| Programming Language | Python 3.10+ |
| Data Manipulation | pandas, NumPy |
| Excel Processing | openpyxl |
| Static Visualisation | Matplotlib, Seaborn |
| Interactive Dashboard | Streamlit |
| Interactive Charts | Plotly |
| UI Engineering | Custom CSS, Inline SVG |
| Client-side Behaviour | JavaScript |
| Development Tools | VS Code, Jupyter Notebook |

### Core Libraries

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat-square&logo=plotly&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0?style=flat-square)

</div>

---

## 08. Installation & Setup

Follow these steps to run the project locally.

### Prerequisites

- Python 3.10 or later.
- Git.
- VS Code or another Python-compatible editor.
- The supplied SIH 2026 Excel workbook.

### Step 1 — Clone the Repository

```bash
git clone https://github.com/ayushi857-dev/SIH-2026-Problem-Catalogue-Intelligence.git

cd SIH-2026-Problem-Catalogue-Intelligence
```

### Step 2 — Create a Virtual Environment

**Windows PowerShell**

```powershell
python -m venv .venv

.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can use:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### Step 3 — Install Dependencies

```bash
python -m pip install --upgrade pip

python -m pip install -r requirements.txt
```

### Step 4 — Execute the Analysis Pipeline

```bash
python sih_real_world_analysis.py
```

This generates the processed catalogue, analytical summaries, reports and static visualisations inside `outputs/`.

### Step 5 — Launch the Interactive Dashboard

```bash
python -m streamlit run app.py
```

The dashboard will become available at:

```text
http://localhost:8501
```

**Important:** Run all commands from the project root using the same activated Python environment.

The dashboard automatically creates the required analysis outputs if they are missing during its first launch.

The analysis script also contains `# %%` cell markers, allowing individual sections to be executed through VS Code or Jupyter Notebook.

---

## 09. Configuration

The project does not require API keys, secrets or environment variables.

| Configuration | Default | Description |
|:---|:---|:---|
| Workbook | `SIH_2026_Problem_Statements.xlsx` | Source Excel workbook in the project root |
| Worksheet | `Problem Statements` | Expected worksheet containing the eight required columns |
| Theme | `light` | Default dashboard appearance |
| Dark Theme | `?theme=dark` | Opens the dashboard in dark mode |
| Start Page | `Dashboard` | Initial dashboard page |
| Analytics Page | `?page=Analytics` | Opens Analytics |
| Explorer Page | `?page=Problem explorer` | Opens Problem Explorer |
| Architecture Page | `?page=Architecture` | Opens Architecture |
| Data Quality Page | `?page=Data quality` | Opens Data Quality |
| Default Port | `8501` | Streamlit application port |

To use a different port:

```bash
python -m streamlit run app.py --server.port 8600
```

---

## 10. Generated Outputs

The analysis pipeline produces structured outputs designed for reproducibility, inspection and further analysis.

| Output File | Description |
|:---|:---|
| `cleaned_sih_problem_statements.csv` | Cleaned catalogue with derived fields, deadline dates, PS sequences, idea count/capacity, title length and quality flags |
| `kpis.csv` | Headline analytical indicators |
| `data_quality_summary.csv` | Column-level data types, missing values and unique-value counts |
| `anomaly_detection_summary.csv` | Duplicate identifier and repeated-title checks |
| `outlier_analysis.csv` | IQR-based outlier analysis |
| `theme_category_crosstab.csv` | Theme and category cross-tabulation |
| `keyword_frequency.csv` | Extracted title-keyword frequencies |
| `category_title_statistics.csv` | Category-level title statistics |
| `analysis_report.md` | Generated Markdown analysis report |
| `figures/` | Static Matplotlib and Seaborn visualisations |

These outputs are generated by the pipeline and are not independent manually maintained datasets.

---

## 11. Analytical Scope & Limitations

Analytical accuracy is important when working with competition catalogues. The project therefore distinguishes between observed catalogue information and derived analytical signals.

### Important Observations

**1. Uniform Deadline**

Every supplied record has the same deadline. The project reports this characteristic without making unsupported deadline-based comparisons.

**2. Uniform Submission Capacity**

Every supplied record contains the same `0/500` submitted/capacity value. This is reported as a catalogue characteristic, not interpreted as actual participation or engagement.

**3. Identifier Interpretation**

`S.No.` and the numeric component of `PS Number` are identifiers. Any correlation between these fields is treated as a diagnostic observation only.

**4. Title-Based Keyword Analysis**

Keyword extraction is performed using problem titles. These signals support preliminary technical categorisation and portfolio planning but cannot replace the complete problem statement or challenge brief.

**5. Source-Dependent Insights**

All conclusions are limited to the information available in the supplied workbook. Missing contextual information is not inferred or fabricated.

---

## 12. Future Roadmap

The following improvements are planned for future development.

- [ ] Integrate complete problem briefs when available.
- [ ] Introduce automated tests for data cleaning and validation functions.
- [ ] Add optional multi-year SIH catalogue comparisons when earlier datasets are supplied.

---

## 13. About the Author

<div align="center">

### Ayushi Shukla❤️

**AI & ML Intern | Data Analytics | Python👨‍💻**

Interested in transforming raw datasets into meaningful analytical insights and building practical, interactive applications.

<br/>

Questions, feedback and suggestions are welcome through GitHub Issues.

<a href="https://github.com/ayushi857-dev">
<img src="https://img.shields.io/badge/GitHub-ayushi857--dev-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Profile"/>
</a>

</div>

---

## 14. Contributing

Contributions and improvements are welcome.

1. Fork the repository.
2. Create a feature branch:

```bash
git checkout -b feature/your-change
```

3. Keep analytical changes reproducible and clearly document derived fields.
4. Run the analysis pipeline:

```bash
python sih_real_world_analysis.py
```

5. Launch the dashboard and verify both light and dark themes.
6. Submit a pull request explaining your changes and include screenshots for UI modifications.

### Regenerating Documentation Assets

After modifying the dashboard or architecture, regenerate the assets:

```bash
python tools/build_assets.py

python tools/capture_screenshots.py
```

For screenshot capture dependencies, install:

```bash
python -m pip install -r requirements-dev.txt
```

---

<div align="center">

### Built with Python, Data Analysis & Streamlit

**SIH 2026 Problem Catalogue Intelligence Dashboard**

*Turning catalogue data into structured insights.*

![Python](https://img.shields.io/badge/Made%20with-Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Powered%20by-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)

</div>
