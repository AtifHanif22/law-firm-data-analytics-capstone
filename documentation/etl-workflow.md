# Data preparation and ETL workflow

Based on Milestone 3 Data Prep & Ethics and the final report. Actual preparation used the client-provided Excel workbook; no external joins were verified.

| Phase | Action and rationale | Quality check |
|---|---|---|
| Extract | Receive authorized matter export; profile columns and blanks; preserve source rows. | Confirm permissions and traceability. |
| Transform identifiers | Fill client identifiers on related follow-on rows, preserve IDs as text, sort by client ID. | Never remove a legitimate repeat matter; verify distinct matter numbers. |
| Transform names and types | Split individual and entity names, retain billing name internally, derive client type. | Flag ambiguity rather than guessing identities. |
| Transform geography | Parse city, province/state, postal and country; normalize formats where supported. | Leave unknown fields missing; flag invalid codes. |
| Transform dates/codes | Convert dates, derive Open Year, standardize law and staff codes. | Investigate year mismatches; don't invent definitions. |
| Transform mixed fields | Separate rate codes and numeric hourly rates; normalize contact formats, extract extensions. | Hourly rate is not revenue; do not guess missing numbers. |
| Load | Use Clean Data as Power BI's matter-level fact table. | Reconcile 3,372 rows, 3,372 distinct matters and 2,285 distinct client IDs. |
| Analyze/communicate | Distinct counts, grouped frequencies, shares, trends and limitations. | Check chart grain, filters and titles; distinguish engagement from satisfaction. |

The workbook has six tabs: Clean Data, Change Log, Detailed Log, Review Flags, Missing Values and Firm Totals. Only Clean Data is the analytical fact table. Detailed Log contains 7,808 changes; Review Flags has 263 entries. The actual logs remain restricted.

## Classification rules
- Individual: supported single-person billing identity; Joint: multiple-person billing identity; Company / Entity: supported organizational identity; Unclear: route to review.
- Repeat client: one client ID linked to two or more distinct matters in the analysis period. Single-matter client: exactly one.
- Matching names across different IDs require review, not automatic merging.
- Preserve normalized law-type codes; obtain client-approved meanings.

## Refresh and handover
1. Obtain an authorized export and safeguard the original.
2. Reapply transformations; preserve legitimate repeat matters.
3. Reconcile rows, IDs, missingness and outstanding review flags.
4. Refresh Power BI from Clean Data; test filters, titles and distinct counts.
5. Record changes and refresh date; review unresolved issues with the data owner.
6. Share approved aggregate outputs and follow retention requirements.
