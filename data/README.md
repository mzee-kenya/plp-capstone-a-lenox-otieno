# Data documentation

## Source and access

- **Dataset:** Online Retail II
- **Creator:** Daqing Chen
- **Publisher:** UCI Machine Learning Repository, dataset 502
- **Citation:** Chen, D. (2012). *Online Retail II* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D
- **Dataset page:** https://archive.ics.uci.edu/dataset/502/online+retail+ii
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Date accessed:** 12 December 2026
- **Download:** `https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip`
- **Raw file:** `data/raw/online_retail_II.xlsx` (downloaded by `python scripts/download_data.py`; not bundled in this ZIP because the execution environment could not reach UCI to retrieve the 43.5 MB workbook).

## Grain and fields

The raw grain is one invoice line item (invoice × stock code), not one unique order and not one customer. The workbook contains two sheets and 1,067,371 rows in total according to UCI.

| Raw field | Meaning | Analytical use |
|---|---|---|
| Invoice | Invoice identifier; values beginning C denote cancellations | Order key / cancellation detection |
| StockCode | Product code | Product dimension |
| Description | Product description | Product label |
| Quantity | Units on invoice line | Units and return detection |
| InvoiceDate | Invoice timestamp | Time series / recency |
| Price | Unit price in GBP | Sales value calculation |
| Customer ID | Customer identifier; may be missing | Pseudonymised customer analysis |
| Country | Customer country | Geographic segmentation |

## Acquisition

Run `python scripts/download_data.py`. The script downloads the official UCI ZIP and extracts the workbook. The raw workbook is never edited in place. If automatic download fails, use the UCI dataset page above, download `online_retail_II.xlsx`, and place it in `data/raw/online_retail_II.xlsx`.

## Ethics and Privacy Statement (Section 3.23)

The raw `Customer ID` is a persistent individual/customer-level identifier. It is treated as personal or potentially identifying data even though the source is a historical commercial dataset. Invoice identifiers can also become linkable when combined with external records. Product descriptions and country are not inherently personal fields, but unusual combinations may increase re-identification risk in small groups.

The analysis does not use names, email addresses, postal addresses, phone numbers or payment credentials; none are provided in the source. Raw customer IDs are not retained in published analytical tables. During cleaning, each non-null customer ID is transformed using SHA-256 with a project-specific salt configured locally through `RETAILPULSE_HASH_SALT` (a fallback salt is provided for reproducibility and must be replaced before any production use). The original ID is dropped before export to SQLite and report tables. Invoice IDs are retained only for transaction aggregation and are not published in customer-level outputs.

Published outputs use aggregated monthly, country, product and RFM-segment summaries. Customer-level exports are not included. Small segment/country groups should be suppressed before external publication if they could reveal an individual. No attempt is made to re-identify customers. The dataset is used for educational analysis, not individual eligibility or automated decisions.

**Residual risk:** A stable pseudonym is still pseudonymous data, not anonymous data. The raw workbook remains subject to careful access control. Do not upload raw customer identifiers or the unmodified workbook to public dashboards. The project-specific hash salt is not a security boundary if the raw IDs are also exposed.
