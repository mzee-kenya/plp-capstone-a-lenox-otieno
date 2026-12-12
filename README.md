# RetailPulse: E-commerce Performance & Customer Intelligence

**PLP Assignment 6A — Track A: Retail and E-commerce Performance**  
**Author:** Lenox Otieno  
**Repository:** `plp-capstone-a-lenox-otieno`  
**Status:** Reproducible project scaffold; run the notebooks in order to generate verified findings.

## 1. Business problem

A UK-based online retailer needs a consistent view of sales performance, product contribution, geographic concentration and customer value. Management must decide where to focus retention activity, which products deserve merchandising attention, and how to monitor commercial performance over time.

**Stakeholder:** Head of E-commerce / Commercial Manager.  
**Decision:** Prioritise customer-retention and product/market actions using evidence from historical transactions.  
**Dataset:** UCI Online Retail II (Chen, 2012), 1,067,371 transaction lines, 1 Dec 2009–9 Dec 2011, CC BY 4.0.

### Analytical questions
1. How do monthly net sales, order counts and average order value change over time?
2. Which products and countries contribute most to positive sales revenue?
3. Which customers are highest value under Recency, Frequency and Monetary (RFM) segmentation?
4. How concentrated is revenue across customers and products?
5. Are invoice basket values statistically different between UK and non-UK orders?

### Success criteria
- All source rows are accounted for in an auditable cleaning log.
- The clean analytical tables load into SQLite and can be rebuilt from the raw workbook.
- At least five SQL questions run, including JOIN, HAVING and a window function.
- EDA includes univariate, bivariate, time-series and segment views.
- KPI definitions, sample sizes, statistical test, effect size and limitations are explicit.
- A stakeholder workbook and presentation can be regenerated from the notebooks.

## 2. Data source, licence and ethics

**Source:** Chen, D. (2012). *Online Retail II* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D  
**Dataset page:** https://archive.ics.uci.edu/dataset/502/online+retail+ii  
**Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0).  
**Date accessed:** 12 December 2026.  
**Grain:** One row per invoice × stock-code line item. Two workbook sheets cover the two collection periods.

See [`data/README.md`](data/README.md) for acquisition, data dictionary, grain and the Ethics and Privacy Statement.

## 3. Tools

Python, NumPy, pandas, Matplotlib, Seaborn, SciPy, SQLite, SQL, Jupyter, openpyxl and ReportLab.

## 4. Repository structure

```text
├── README.md
├── requirements.txt
├── data/
│   ├── README.md
│   ├── raw/                  # Downloaded workbook is not bundled
│   └── processed/            # Generated clean files / SQLite database
├── src/
│   ├── __init__.py
│   └── cleaning.py
├── notebooks/
│   ├── 01_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_analysis.ipynb
├── sql/queries.sql
├── scripts/
│   ├── download_data.py
│   └── build_visual_report.py
├── outputs/
│   ├── figures/
│   └── tables/
└── reports/
    ├── executive_summary.pdf
    ├── executive_summary.md
    ├── visual_report.pdf
    ├── slides.pdf
    └── stakeholder_summary.xlsx
```

## 5. How to run

Use Python 3.10 or newer.

```bash
git clone https://github.com/<your-github-username>/plp-capstone-a-lenox-otieno.git
cd plp-capstone-a-lenox-otieno
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/download_data.py
```

Then open Jupyter and run **all cells in order**:
1. `notebooks/01_cleaning.ipynb`
2. `notebooks/02_eda.ipynb`
3. `notebooks/03_analysis.ipynb`

The first notebook builds `data/processed/retailpulse.sqlite` and reusable clean tables. The later notebooks read those outputs. Do not skip notebook 01. After notebook 03, run `python scripts/build_visual_report.py` to replace the included visual-report blueprint with a data-backed PDF.

### Dashboard link
**Pending publication:** Build the Looker Studio dashboard from the generated monthly, product, country and RFM summary CSVs in `outputs/tables/`. Paste the published, viewer-accessible URL here before LMS submission. A local visual report blueprint is included; it is not a live dashboard.

## 6. Key findings and recommendations

**This section is intentionally populated by the executed analysis, not guessed.** After running the notebooks, copy the quantified findings from notebook 03 into this section and the executive summary. Do not submit this scaffold with the findings section uncompleted.

Recommended decision framework:
- Target retention campaigns at the RFM segments with high monetary value and elevated recency.
- Review product availability and promotion decisions using revenue contribution and repeat-order evidence.
- Monitor monthly revenue and average order value together; revenue alone can hide order-volume changes.
- Treat international-market expansion as a separate decision requiring margin, shipping and acquisition-cost data.

## 7. Limitations

The data is historical (2009–2011), covers one retailer, and records invoice-level sales rather than costs, marketing spend, stock availability or customer demographics. Unit price × quantity is sales value, not profit. Customer IDs are absent for some lines. The dataset cannot establish causation or describe current retail conditions. Return and cancellation treatment is documented in the cleaning log.

## 8. Author

**Lenox Otieno** — Junior Data Analyst | Python • SQL • pandas • Data Visualisation  
GitHub: https://github.com/mzee-kenya

## 9. Submission checklist

- [ ] Confirm instructor approval of Track A and dataset.
- [ ] Download raw workbook and retain it under `data/raw/` (do not commit if repository size policy advises otherwise).
- [ ] Execute all notebooks from a clean kernel, in order.
- [ ] Review actual outputs, update quantified findings and recommendations.
- [ ] Publish Looker Studio dashboard and add its live URL above.
- [ ] Upload repository URL, dashboard/report link and slides to PLP LMS.
- [ ] Make repository public.
