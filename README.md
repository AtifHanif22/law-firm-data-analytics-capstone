# Law Firm Data Analytics Capstone

Atif Hanif — MGMT-6219, Fanshawe College, Fall 2026  
Riipen industry project

## About the project

Our group worked with a law firm to understand client activity and identify opportunities to improve its services. The original goal was to analyze customer feedback, but the available data did not include actual feedback or satisfaction scores. We focused on client engagement, legal matters, billing locations and data quality.

We prepared a cleaned Excel workbook, a Power BI dashboard with two pages, a final report and a presentation. The records cover December 1999 to November 2, 2026.

## My role

My assigned role was **Report & Strategy Lead**. My main responsibilities were to combine the team's findings, develop recommendations and support quality checks. I also shared responsibility for project planning and scope definition. The data cleaning, analysis and dashboard were completed collaboratively by the group.

## Skills and tools

- Microsoft Excel: data preparation, data cleaning and classification — [ETL workflow](documentation/etl-workflow.md).
- Power BI: KPI cards, charts, filters and dashboards — [dashboard evidence](dashboard/README.md).
- Descriptive analytics: counts, percentages and trend analysis — [aggregate results](data/verified-aggregate-results.csv).
- Data quality: checking client IDs, matter numbers and missing values — [KPI definitions](documentation/kpi-definitions.md).
- Reporting and data storytelling: interpreting findings and making recommendations — [project summary](reports/project-summary.md).
- Data governance: documenting fields and protecting confidential information — [data dictionary](documentation/data-dictionary.md).

## Project highlights

- Our dataset contained **3,372 distinct legal matters and 2,285 distinct client IDs**.
- 574 clients had more than one recorded matter, representing 25.1% of all client IDs. This shows repeat activity, not customer satisfaction.
- REP was the most common law-type code with 1,547 matters (45.9%). Its business definition needs to be confirmed.
- Milton was the most common recorded billing city with 1,090 matters (32.3%).
- The workbook documented 7,808 changes and 263 review-flag entries. The review flags identify issues that still need attention.

## Dashboard evidence

![KPI cards from the original Power BI dashboard](dashboard/power-bi-kpis.png)

![Repeat and single-matter clients from the original dashboard](dashboard/power-bi-engagement.png)

See the [dashboard folder](dashboard/) for a separate summary chart prepared for the portfolio using the verified workbook totals. The chart is not an original Power BI screenshot.

## How to navigate the repository

| Folder | Contents |
|---|---|
| [dashboard/](dashboard/) | Original dashboard excerpts and a separate summary chart |
| [data/](data/) | Aggregated results from the cleaned workbook |
| [documentation/](documentation/) | Data preparation steps, dictionary, KPI definitions and quality notes |
| [reports/](reports/) | Summary of findings and business recommendations |

## Privacy and client note

Client permission for portfolio sharing was obtained. To protect confidentiality, the original dataset, cleaned record-level workbook and Power BI file containing underlying client data are not included. Only aggregated results and selected dashboard excerpts are shared; names, exact addresses, phone numbers and matter descriptions are excluded.

## Acknowledgements

This project was completed by Group 1 in the MGMT-6219 Data Analytics Capstone course at Fanshawe College through Riipen. The portfolio documents our team's work and my assigned responsibilities.
