# Looker Studio dashboard build instructions

The project ZIP cannot publish a live dashboard into your Google account. After running notebooks 01–03, upload these CSVs to Google Sheets or connect them as files:
- `outputs/tables/monthly_trend.csv`
- `outputs/tables/rfm_segment_summary.csv`
- `outputs/tables/top_products.csv`
- `outputs/tables/country_summary.csv`
- `outputs/tables/kpi_scorecard.csv`

Create one Looker Studio report with:
1. KPI scorecards: positive sales revenue, orders, average order value, identified customers.
2. Time-series chart: monthly revenue.
3. Country breakdown: top countries by revenue.
4. Product breakdown: top products by revenue.
5. RFM segment chart: customer count and segment revenue.
6. Filter controls: invoice month/date and country; RFM segment where relevant.

Use GBP (£), clear chart titles, consistent number formats and a source note: UCI Online Retail II, accessed 12 Dec 2026. Do not connect or expose raw customer IDs. Publish as viewer-accessible and paste the URL into README.md and the LMS submission.
