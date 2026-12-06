# SIH 2026 Real-World Problem Catalogue Analysis

## Scope and source

Generated from `SIH_2026_Problem_Statements.xlsx`, worksheet `Problem Statements`, with **226** official records. This is a catalogue analysis, not a measurement of deployed solution outcomes.

## Data quality and preprocessing

- Source fields: S.No., Organization, Problem Statement Title, Category, PS Number, Submitted Idea(s) Count, Theme, Deadline for Idea Submission.
- Missing source values before cleaning: **0**; after cleaning: **0**.
- Exact duplicates: **0**; duplicate PS Numbers: **0**; duplicate serial numbers: **0**.
- Type corrections: serial number and PS suffix to integer; deadline to date; `Submitted Idea(s) Count` split into submitted ideas and capacity. Official wording was not semantically changed.

## KPIs

| KPI | Value |
| --- | --- |
| Total official problem statements | 226 |
| Participating organisations | 30 |
| Themes represented | 18 |
| Software problem statements | 172 |
| Software share | 76.1% |
| Largest theme | Miscellaneous (38) |
| Largest contributing organisation | AICTE (34) |
| Unique deadlines in supplied data | 1 |
| Uniform supplied idea count / capacity | 0/500 |
| Exact duplicate source records | 0 |

## Findings

- **Theme concentration:** `Miscellaneous` is largest with **38** statements. Use this as an opportunity-volume indicator, not an impact score.
- **Solution mix:** software is **76.1%** of the catalogue. The theme/category chart shows where hardware capability is still important.
- **Sponsor focus:** `AICTE` contributes **34** statements, making it a high-priority source for detailed brief research.
- **Theme/category association:** Cramer's V is **0.32**. This is descriptive association, not causation.
- **Title signals:** word counts, title-length distribution, and title keywords come only from official titles. They support initial triage, not final challenge selection.
- **Correlation warning:** serial number and PS sequence are identifiers, so their correlations are diagnostic only.
- Constant numeric fields are excluded from the correlation heatmap because their correlations are undefined; common English words and the recurring `Student Innovation` title prefix are excluded from the keyword chart.

## Missingness, outliers, and anomaly detection

- Every record has deadline **20 September 2026** and idea count/capacity **0/500**. No credible deadline trend, utilisation comparison, or engagement inference can be made from a constant field.
- IQR analysis is limited to title lengths and varying numeric fields. Constant count fields are not suitable for an IQR outlier test.
- **34** records fall in **1** repeated-title group(s). They are kept because generic titles can legitimately have different PS Numbers and themes.

## SIH problem contribution and recommendations

This analysis turns a long official catalogue into a prioritisation map. Teams can match their software/hardware capabilities to theme mix; mentors can route early research using organisation concentration and title keywords; coordinators can review repeated or unusually brief titles for clarity. For a solution-matching or impact model, request full briefs, locations, team profiles, submission timestamps, evaluation scores, and deployment outcomes.

1. Select a challenge only after reading its full official brief and validating its PS Number.
2. Build capability pools around high-volume themes while retaining hardware capacity where the category mix requires it.
3. Prioritise detailed research on the most active organisations' briefs.
4. Do not claim success rates, demand trends, or real-world impact from this workbook alone; enrich it with operational and outcome data.

## Final conclusion

The supplied SIH catalogue is complete, has unique official identifiers, and supports reliable portfolio-level EDA and data-quality monitoring. Its constant deadline and submission fields prevent valid temporal, engagement, or outcome analysis without additional SIH data.
