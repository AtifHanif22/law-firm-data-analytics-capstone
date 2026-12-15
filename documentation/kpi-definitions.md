# KPI definitions and dashboard quality review

Full history through November 2, 2026.

| Metric | Definition | Verified result |
|---|---|---:|
| Total matters | Distinct Matter No. | 3,372 |
| Total clients | Distinct Client ID | 2,285 |
| Repeat clients | Client IDs with at least two distinct matters | 574 |
| Single-matter clients | Client IDs with exactly one distinct matter | 1,711 |
| Repeat client rate | Repeat clients / total clients | 25.12% (25.1% displayed) |
| Mean matters per client | Matters / clients | 1.48 |
| REP share | REP matter IDs / total matters | 45.88% |
| Missing city | Blank city rows / matter rows | 7.80% |
| Missing country | Blank country rows / matter rows | 7.00% |

## Counting approach
Use distinct matter IDs for matters and distinct client IDs for clients. To identify repeat clients, count distinct matters for each client ID and classify clients with two or more matters. Define the reporting period clearly and use consistent filters. These definitions summarize the project's KPI logic.

## Quality findings
- Page 1 law-type chart labeled matters shows 1,040 for REP, matching distinct clients rather than 1,547 distinct matters. Rename it or use distinct Matter No.; the portfolio reconstruction uses matter counts.
- Country and responsible-lawyer client counts differ slightly from workbook totals; test filters and field definitions.
- The original city table uses Detailed Log (change rows); use Clean Data instead.
- Page 2 headline KPIs reconcile; live DAX, slicers and accessibility were not independently tested in Power BI Desktop.
- 2026 data stops November 2; do not treat it as a full-year growth comparison.
