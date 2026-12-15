# Data dictionary

Grain: one matter per row. Matter No. uniquely identifies matters; Client ID can recur. The following summarizes all 31 columns of the restricted Clean Data worksheet.

| Field(s) | Type | Definition / lineage |
|---|---|---|
| Client ID | Text | Source client identifier, filled on supported related rows |
| Billing Name | Text | Normalized source name; restricted |
| Client Type | Category | Derived Individual, Joint (2+ people), Company / Entity, Unclear - review |
| Last Name; First Name | Text | Derived name components; restricted |
| Company / Entity Name | Text | Derived organization name; restricted |
| Major Client ID | Text | Related-client identifier; restricted |
| Intro Lawyer | Text | Introducing lawyer code; restricted |
| Matter No. | Text | Distinct matter identifier; normalized |
| Matter Description | Text | Source free text; restricted |
| Law Type | Text | Standardized source code; meaning unverified |
| Open Date | Date | Converted matter opening date |
| Open Year | Integer | Calendar year derived from Open Date |
| Responsible Lawyer; Assigned Lawyer | Text | Source staff codes; restricted |
| Other Staff | Text | Normalized staff code/name; restricted |
| Rate Code | Text | Non-numeric portion of mixed Rate field |
| Hourly Rate ($) | Decimal | Derived billing rate, not revenue |
| Billing Address | Text | Source address, normalized; restricted |
| City | Text | Parsed and normalized billing city |
| Province/State | Text | Parsed/normalized region |
| Postal Code | Text | Parsed postal or ZIP code; restricted |
| Postal FSA | Text | Derived Canadian postal prefix; restricted |
| Postal Status | Category | Derived validity/completeness flag |
| Country | Text | Parsed/normalized country where supported |
| Business Phone; Home Phone; Fax | Text | Normalized contact numbers; restricted |
| Business Ext | Text | Derived phone extension; restricted |
| Phone Notes | Text | Non-number notes; restricted |
| Source Row | Integer | Audit trace to source row; restricted |

The public synthetic sample contains matter_id, client_id, open_year, law_type, billing_city and client_type. IDs, city labels, codes and rows are invented; one missing city illustrates missingness.
