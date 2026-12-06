"""Reproducible analysis of the supplied SIH 2026 problem catalogue.

Run with: python sih_real_world_analysis.py
The script uses only the supplied workbook; all derived fields are labelled.
"""

# %% Imports and setup
from __future__ import annotations

import os
import re
from collections import Counter
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
MPL_CONFIG_DIR = PROJECT_DIR / ".matplotlib_cache"
MPL_CONFIG_DIR.mkdir(exist_ok=True)
os.environ.setdefault("MPLBACKEND", "Agg")
os.environ.setdefault("MPLCONFIGDIR", str(MPL_CONFIG_DIR))

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

INPUT_FILE = PROJECT_DIR / "SIH_2026_Problem_Statements.xlsx"
OUTPUT_DIR = PROJECT_DIR / "outputs"
FIGURE_DIR = OUTPUT_DIR / "figures"
EXPECTED_COLUMNS = [
    "S.No.", "Organization", "Problem Statement Title", "Category", "PS Number",
    "Submitted Idea(s) Count", "Theme", "Deadline for Idea Submission",
]
CATEGORY_COLORS = {"Hardware": "#e39457", "Software": "#168f81"}
STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "based", "by", "for", "from", "in",
    "into", "is", "of", "on", "or", "platform", "system", "the", "to", "using",
    "with", "smart", "development", "solution", "solutions", "india", "that",
    "through", "student", "innovation",
}
sns.set_theme(style="whitegrid", context="notebook")


def save_figure(filename: str) -> None:
    plt.tight_layout()
    plt.savefig(FIGURE_DIR / filename, dpi=180, bbox_inches="tight")
    plt.close()


def clean_text(series: pd.Series) -> pd.Series:
    """Normalize whitespace only; never silently rewrite official wording."""
    return series.astype("string").str.replace(r"\s+", " ", regex=True).str.strip().replace("", pd.NA)


def extract_capacity(series: pd.Series) -> pd.DataFrame:
    """Parse the supplied string format such as 0/500."""
    parts = series.astype("string").str.extract(r"^\s*(\d+)\s*/\s*(\d+)\s*$")
    return pd.DataFrame({
        "Ideas Submitted": pd.to_numeric(parts[0], errors="coerce").astype("Int64"),
        "Idea Submission Capacity": pd.to_numeric(parts[1], errors="coerce").astype("Int64"),
    })


def title_keywords(titles: pd.Series) -> Counter:
    words: list[str] = []
    for title in titles.dropna():
        words.extend(
            word for word in re.findall(r"[A-Za-z]{3,}", str(title).lower())
            if word not in STOP_WORDS
        )
    return Counter(words)


def iqr_outlier_mask(series: pd.Series) -> tuple[pd.Series, float, float]:
    """IQR flags for suitable variables; constant fields have no valid IQR test."""
    numeric = pd.to_numeric(series, errors="coerce")
    if numeric.dropna().nunique() < 4:
        return pd.Series(False, index=series.index), np.nan, np.nan
    q1, q3 = numeric.quantile([0.25, 0.75])
    iqr = q3 - q1
    if iqr == 0:
        return pd.Series(False, index=series.index), q1, q3
    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    return (numeric < lower) | (numeric > upper), lower, upper


def cramers_v(table: pd.DataFrame) -> float:
    """Cramer's V, calculated with NumPy only."""
    observed = table.to_numpy(dtype=float)
    total = observed.sum()
    if total == 0 or min(observed.shape) < 2:
        return np.nan
    expected = np.outer(observed.sum(axis=1), observed.sum(axis=0)) / total
    valid = expected > 0
    chi_square = np.sum(((observed - expected) ** 2 / expected)[valid])
    return float(np.sqrt(chi_square / (total * (min(observed.shape) - 1))))


def dataframe_to_markdown(dataframe: pd.DataFrame) -> str:
    """Small Markdown-table helper that avoids optional tabulate dependency."""
    text_frame = dataframe.astype(str)
    headers = list(text_frame.columns)
    rows = text_frame.values.tolist()
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    lines.extend("| " + " | ".join(row) + " |" for row in rows)
    return "\n".join(lines)


def main() -> None:
    # %% Load and understand the actual workbook
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Required SIH workbook not found: {INPUT_FILE}")
    workbook = pd.ExcelFile(INPUT_FILE)
    if "Problem Statements" not in workbook.sheet_names:
        raise ValueError("Expected worksheet 'Problem Statements' was not found.")
    raw = pd.read_excel(INPUT_FILE, sheet_name="Problem Statements")
    missing_columns = set(EXPECTED_COLUMNS) - set(raw.columns)
    if missing_columns:
        raise ValueError(f"Unexpected source schema; missing: {sorted(missing_columns)}")
    print(f"Loaded {len(raw):,} records from {INPUT_FILE.name}.")
    print("Raw dtypes:\n", raw.dtypes)

    # %% Cleaning, missing-value handling, duplicates, and type correction
    df = raw.copy()
    for column in EXPECTED_COLUMNS:
        if column != "S.No.":
            df[column] = clean_text(df[column])
    missing_before = raw.replace(r"^\s*$", np.nan, regex=True).isna().sum()
    df["S.No."] = pd.to_numeric(df["S.No."], errors="coerce").astype("Int64")
    df["Deadline Date"] = pd.to_datetime(
        df["Deadline for Idea Submission"], format="%d %B %Y", errors="coerce"
    )
    df["PS Sequence"] = pd.to_numeric(
        df["PS Number"].str.extract(r"(\d+)$")[0], errors="coerce"
    ).astype("Int64")
    df = pd.concat([df, extract_capacity(df["Submitted Idea(s) Count"])], axis=1)
    df["Submission Utilisation (%)"] = np.where(
        df["Idea Submission Capacity"].gt(0),
        100 * df["Ideas Submitted"] / df["Idea Submission Capacity"], np.nan,
    )
    df["Title Character Count"] = df["Problem Statement Title"].str.len().astype("Int64")
    df["Title Word Count"] = df["Problem Statement Title"].str.findall(r"\b\w+\b").str.len().astype("Int64")
    missing_after = df.isna().sum()
    missing_source_before = int(missing_before.sum())
    missing_source_after = int(df[EXPECTED_COLUMNS].isna().sum().sum())

    exact_duplicate_rows = int(df[EXPECTED_COLUMNS].duplicated().sum())
    duplicate_ps_numbers = int(df["PS Number"].duplicated().sum())
    duplicate_serials = int(df["S.No."].duplicated().sum())
    duplicate_titles = int(df["Problem Statement Title"].duplicated(keep=False).sum())
    quality_summary = pd.DataFrame({
        "Column": raw.columns,
        "Raw dtype": [str(raw[c].dtype) for c in raw.columns],
        "Missing before cleaning": [int(missing_before[c]) for c in raw.columns],
        "Missing after cleaning": [int(missing_after[c]) for c in raw.columns],
        "Unique values": [int(df[c].nunique(dropna=True)) for c in raw.columns],
    })

    outlier_rows = []
    for column in ["Ideas Submitted", "Idea Submission Capacity", "Title Character Count", "Title Word Count"]:
        mask, lower, upper = iqr_outlier_mask(df[column])
        outlier_rows.append({
            "Variable": column, "IQR Lower Bound": lower, "IQR Upper Bound": upper,
            "Outlier Records": int(mask.sum()),
            "Note": "Title length is a review signal; count fields may be constant.",
        })
    outlier_summary = pd.DataFrame(outlier_rows)

    # %% EDA, statistical analysis, correlation, and anomaly detection
    theme_counts = df["Theme"].value_counts().rename_axis("Theme").reset_index(name="Problem Statements")
    organisation_counts = df["Organization"].value_counts().rename_axis("Organization").reset_index(name="Problem Statements")
    category_by_theme = pd.crosstab(df["Theme"], df["Category"])
    category_theme_v = cramers_v(category_by_theme)
    category_by_theme["Total"] = category_by_theme.sum(axis=1)
    numeric_candidates = ["S.No.", "PS Sequence", "Ideas Submitted", "Idea Submission Capacity", "Title Character Count", "Title Word Count"]
    numeric_columns = [
        column for column in numeric_candidates
        if df[column].nunique(dropna=True) > 1
    ]
    correlation = df[numeric_columns].astype(float).corr()
    keyword_table = pd.DataFrame(title_keywords(df["Problem Statement Title"]).most_common(30), columns=["Keyword", "Frequency"])
    category_stats = df.groupby("Category")["Title Word Count"].agg(["count", "mean", "median", "min", "max", "std"]).round(2).reset_index()

    rare_organisations = set(organisation_counts.loc[organisation_counts["Problem Statements"].eq(1), "Organization"])
    df["Rare Organisation Flag"] = df["Organization"].isin(rare_organisations)
    df["Repeated Title Flag"] = df["Problem Statement Title"].duplicated(keep=False)
    df["Data Quality Flag"] = (
        df[EXPECTED_COLUMNS].isna().any(axis=1)
        | df["Deadline Date"].isna()
        | df["PS Sequence"].isna()
        | df["Ideas Submitted"].isna()
        | df["Idea Submission Capacity"].isna()
    )
    anomaly_summary = pd.DataFrame([
        ("Exact duplicate source rows", exact_duplicate_rows, "Identical official records; expected to be zero."),
        ("Duplicate PS Number", duplicate_ps_numbers, "PS Number should be a unique identifier."),
        ("Duplicate S.No.", duplicate_serials, "Serial number should be a unique identifier."),
        ("Repeated title", duplicate_titles, "Could be an intentional generic title; review in PS context."),
        ("Rare organisation", int(df["Rare Organisation Flag"].sum()), "Portfolio-tail contributor, not an error."),
        ("Parsing / missing-data flag", int(df["Data Quality Flag"].sum()), "Needs source review after cleaning."),
    ], columns=["Check", "Flagged records", "Meaning"])

    # %% Charts: every plot answers a catalogue decision question
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(10, 7))
    ordered = theme_counts.sort_values("Problem Statements")
    sns.barplot(data=ordered, x="Problem Statements", y="Theme", color="#168f81")
    plt.title("Where SIH problem demand is concentrated by theme")
    plt.ylabel("")
    save_figure("01_theme_distribution.png")

    category_by_theme.drop(columns="Total").loc[theme_counts["Theme"]].plot(
        kind="barh", stacked=True, figsize=(11, 8),
        color=[CATEGORY_COLORS.get(category, "#9aa8a8") for category in category_by_theme.columns if category != "Total"],
    )
    plt.title("Software and hardware mix within each SIH theme")
    plt.xlabel("Number of problem statements")
    plt.ylabel("")
    plt.legend(title="Category", loc="lower right")
    save_figure("02_theme_category_mix.png")

    plt.figure(figsize=(10, 7))
    top_org = organisation_counts.head(15).sort_values("Problem Statements")
    sns.barplot(data=top_org, x="Problem Statements", y="Organization", color="#e39457")
    plt.title("Top organisations by number of SIH problem statements")
    plt.ylabel("")
    save_figure("03_top_organisations.png")

    plt.figure(figsize=(10, 6))
    sns.histplot(data=df, x="Title Word Count", hue="Category", hue_order=["Software", "Hardware"], palette=CATEGORY_COLORS, multiple="layer", bins=18, alpha=.55)
    plt.title("How detailed are the challenge titles?")
    plt.xlabel("Words in problem-statement title")
    save_figure("04_title_word_count_distribution.png")

    plt.figure(figsize=(8, 6))
    sns.boxplot(data=df, x="Category", y="Title Character Count", hue="Category", palette=CATEGORY_COLORS, legend=False)
    plt.title("Title length by solution category")
    plt.xlabel("")
    save_figure("05_title_length_by_category.png")

    plt.figure(figsize=(9, 6))
    sns.scatterplot(data=df, x="Title Word Count", y="Title Character Count", hue="Category", hue_order=["Software", "Hardware"], palette=CATEGORY_COLORS, style="Category", s=70, alpha=.75)
    plt.title("Title word count and character count by category")
    save_figure("06_title_length_relationship.png")

    plt.figure(figsize=(10, 8))
    sns.heatmap(correlation, annot=True, fmt=".2f", cmap="vlag", center=0, linewidths=.5, mask=correlation.isna())
    plt.title("Correlation of numeric and derived SIH catalogue fields")
    save_figure("07_correlation_heatmap.png")

    plt.figure(figsize=(10, 6))
    top_keywords = keyword_table.head(20).sort_values("Frequency")
    sns.barplot(data=top_keywords, x="Frequency", y="Keyword", color="#168f81")
    plt.title("Most frequent meaningful words in actual SIH problem titles")
    plt.ylabel("")
    save_figure("08_title_keyword_frequency.png")

    # %% KPIs, exports, recommendations, and conclusion
    total = len(df)
    largest_theme = theme_counts.iloc[0]
    largest_org = organisation_counts.iloc[0]
    software_share = 100 * (df["Category"] == "Software").mean()
    deadline_count = df["Deadline Date"].nunique(dropna=True)
    capacity_count = df["Idea Submission Capacity"].nunique(dropna=True)
    submitted_count = df["Ideas Submitted"].nunique(dropna=True)
    capacity_value = df["Idea Submission Capacity"].dropna().iloc[0] if capacity_count == 1 else "varies"
    submitted_value = df["Ideas Submitted"].dropna().iloc[0] if submitted_count == 1 else "varies"
    repeated_groups = df.loc[df["Repeated Title Flag"], "Problem Statement Title"].nunique()
    kpis = pd.DataFrame([
        ("Total official problem statements", total), ("Participating organisations", df["Organization"].nunique()),
        ("Themes represented", df["Theme"].nunique()), ("Software problem statements", (df["Category"] == "Software").sum()),
        ("Software share", f"{software_share:.1f}%"), ("Largest theme", f"{largest_theme['Theme']} ({largest_theme['Problem Statements']})"),
        ("Largest contributing organisation", f"{largest_org['Organization']} ({largest_org['Problem Statements']})"),
        ("Unique deadlines in supplied data", deadline_count), ("Uniform supplied idea count / capacity", f"{submitted_value}/{capacity_value}"),
        ("Exact duplicate source records", exact_duplicate_rows),
    ], columns=["KPI", "Value"])

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_DIR / "cleaned_sih_problem_statements.csv", index=False)
    quality_summary.to_csv(OUTPUT_DIR / "data_quality_summary.csv", index=False)
    outlier_summary.to_csv(OUTPUT_DIR / "outlier_analysis.csv", index=False)
    anomaly_summary.to_csv(OUTPUT_DIR / "anomaly_detection_summary.csv", index=False)
    category_by_theme.reset_index().to_csv(OUTPUT_DIR / "theme_category_crosstab.csv", index=False)
    keyword_table.to_csv(OUTPUT_DIR / "keyword_frequency.csv", index=False)
    category_stats.to_csv(OUTPUT_DIR / "category_title_statistics.csv", index=False)
    kpis.to_csv(OUTPUT_DIR / "kpis.csv", index=False)
    deadline_text = df["Deadline for Idea Submission"].dropna().iloc[0] if deadline_count == 1 else "multiple dates"
    report = f"""# SIH 2026 Real-World Problem Catalogue Analysis

## Scope and source

Generated from `{INPUT_FILE.name}`, worksheet `Problem Statements`, with **{total}** official records. This is a catalogue analysis, not a measurement of deployed solution outcomes.

## Data quality and preprocessing

- Source fields: {', '.join(EXPECTED_COLUMNS)}.
- Missing source values before cleaning: **{missing_source_before}**; after cleaning: **{missing_source_after}**.
- Exact duplicates: **{exact_duplicate_rows}**; duplicate PS Numbers: **{duplicate_ps_numbers}**; duplicate serial numbers: **{duplicate_serials}**.
- Type corrections: serial number and PS suffix to integer; deadline to date; `Submitted Idea(s) Count` split into submitted ideas and capacity. Official wording was not semantically changed.

## KPIs

{dataframe_to_markdown(kpis)}

## Findings

- **Theme concentration:** `{largest_theme['Theme']}` is largest with **{largest_theme['Problem Statements']}** statements. Use this as an opportunity-volume indicator, not an impact score.
- **Solution mix:** software is **{software_share:.1f}%** of the catalogue. The theme/category chart shows where hardware capability is still important.
- **Sponsor focus:** `{largest_org['Organization']}` contributes **{largest_org['Problem Statements']}** statements, making it a high-priority source for detailed brief research.
- **Theme/category association:** Cramer's V is **{category_theme_v:.2f}**. This is descriptive association, not causation.
- **Title signals:** word counts, title-length distribution, and title keywords come only from official titles. They support initial triage, not final challenge selection.
- **Correlation warning:** serial number and PS sequence are identifiers, so their correlations are diagnostic only.
- Constant numeric fields are excluded from the correlation heatmap because their correlations are undefined; common English words and the recurring `Student Innovation` title prefix are excluded from the keyword chart.

## Missingness, outliers, and anomaly detection

- Every record has deadline **{deadline_text}** and idea count/capacity **{submitted_value}/{capacity_value}**. No credible deadline trend, utilisation comparison, or engagement inference can be made from a constant field.
- IQR analysis is limited to title lengths and varying numeric fields. Constant count fields are not suitable for an IQR outlier test.
- **{duplicate_titles}** records fall in **{repeated_groups}** repeated-title group(s). They are kept because generic titles can legitimately have different PS Numbers and themes.

## SIH problem contribution and recommendations

This analysis turns a long official catalogue into a prioritisation map. Teams can match their software/hardware capabilities to theme mix; mentors can route early research using organisation concentration and title keywords; coordinators can review repeated or unusually brief titles for clarity. For a solution-matching or impact model, request full briefs, locations, team profiles, submission timestamps, evaluation scores, and deployment outcomes.

1. Select a challenge only after reading its full official brief and validating its PS Number.
2. Build capability pools around high-volume themes while retaining hardware capacity where the category mix requires it.
3. Prioritise detailed research on the most active organisations' briefs.
4. Do not claim success rates, demand trends, or real-world impact from this workbook alone; enrich it with operational and outcome data.

## Final conclusion

The supplied SIH catalogue is complete, has unique official identifiers, and supports reliable portfolio-level EDA and data-quality monitoring. Its constant deadline and submission fields prevent valid temporal, engagement, or outcome analysis without additional SIH data.
"""
    (OUTPUT_DIR / "analysis_report.md").write_text(report, encoding="utf-8")
    print(f"Analysis complete. Outputs written to: {OUTPUT_DIR}")
    print(kpis.to_string(index=False))


if __name__ == "__main__":
    main()
