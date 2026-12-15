# Law Firm Data Analytics Capstone

**Atif Hanif · Fanshawe College · MGMT-6219 · Riipen industry project · Fall 2026**

## About the project
Our team partnered with a Canadian law firm to explore how client and legal matter records could inform service improvement. The original customer-feedback objective was refined because no survey ratings were available. We analyzed historical engagement, matter volume, billing geography and data quality instead. The team prepared a cleaned Excel workbook, two interactive Power BI pages, an analytical report and a presentation.

The dataset spans December 1999 to November 2, 2026. A row represents a legal matter, not a unique client.

## My role
I was the **Report & Strategy Lead**, responsible for content integration, recommendations and quality checks. I co-owned planning and scope definition and collaborated on the final deliverables. ETL, descriptive analysis and dashboard development were collective team work; I do not claim sole authorship.

## Key skills and tools
- **Excel and ETL:** profiling, standardization, feature derivation and audit logs — [workflow](documentation/etl-workflow.md), [data dictionary](documentation/data-dictionary.md).
- **Descriptive analytics and quality assurance:** distinct counts, frequencies, shares and comparable periods — [KPI definitions](documentation/kpi-definitions.md), [aggregate evidence](data/verified-aggregate-results.csv).
- **Power BI and data storytelling:** KPI cards, charts and slicers — [dashboard evidence](dashboard/README.md).
- **Business strategy:** evidence-based recommendations and limitations — [report summary](reports/project-summary.md).
- **Data governance and reproducibility:** [synthetic sample](data/synthetic-matters.csv), [commented Python validation example](analysis/validate_sample.py). The script is a portfolio demonstration, not original team ETL code.

## Project highlights
- **3,372 distinct legal matters** associated with **2,285 distinct client IDs**; 574 had multiple matters (25.1%), while 1,711 had only one. Repeat activity indicates engagement, not measured satisfaction.
- **1,547 matters (45.9%)** used the REP law-type code. Code meaning requires client confirmation; the concentration supports demand-planning discussions.
- **1,090 matters (32.3%)** recorded Milton as the billing city; this is a billing location, not necessarily where service was delivered.
- **7,808 logged cell changes and 263 review-flag entries** demonstrate traceability; flags are not necessarily unique matters.
- Two Power BI pages supported engagement and geographic analysis. Quality review identified a law-type chart that counted clients under a matter-count label; the verified chart below uses the correct grain.

## Dashboard evidence
![Verified aggregate findings](dashboard/verified-insights.png)

*Portfolio reconstruction from verified Clean Data results, not a replacement for the original interactive Power BI report.*

![Original Power BI KPI excerpt](dashboard/power-bi-kpis.png)

*Original page 2 KPI excerpt, cropped to exclude unnecessary detail.*

## How to navigate
| Folder | Contents |
|---|---|
| [dashboard/](dashboard/) | Original aggregate excerpts and corrected static visual |
| [data/](data/) | Verified aggregated results and entirely synthetic sample |
| [documentation/](documentation/) | ETL, dictionary, KPI logic, quality and privacy notes |
| [analysis/](analysis/) | Reproducible sample validation in Python |
| [reports/](reports/) | Employer-facing summary and recommendations |

## Privacy and client note
Client permission for portfolio sharing was confirmed by the portfolio author. This repository uses minimum necessary aggregates and synthetic records. Identifiable original and cleaned records, names, contact details, exact addresses, free-text matter descriptions, staff-level records, detailed audit logs and the data-bearing PBIX are not published. Smaller groups are not shown individually. The original interactive file remains available through authorized project channels only.

## Acknowledgements
Group 1, MGMT-6219 Data Analytics Capstone, Fanshawe College, Professor Ellen Husk, and the Riipen industry partner. This is an individual portfolio of a collaborative project, with additional portfolio-specific documentation and examples.

**GitHub:** [AtifHanif22](https://github.com/AtifHanif22)
