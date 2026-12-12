from pathlib import Path
import pandas as pd
from reportlab.lib.pagesizes import landscape, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "reports/visual_report.pdf"
TABLES = ROOT / "outputs/tables"
FIGS = ROOT / "outputs/figures"

def main():
    required = ["kpi_scorecard.csv","monthly_trend.csv","rfm_segment_summary.csv","top_products.csv","country_summary.csv","statistical_test.csv"]
    missing = [f for f in required if not (TABLES/f).exists()]
    if missing:
        raise FileNotFoundError(f"Run notebooks 01–03 first; missing outputs: {missing}")
    kpi = pd.read_csv(TABLES/"kpi_scorecard.csv")
    monthly = pd.read_csv(TABLES/"monthly_trend.csv")
    rfm = pd.read_csv(TABLES/"rfm_segment_summary.csv")
    products = pd.read_csv(TABLES/"top_products.csv")
    countries = pd.read_csv(TABLES/"country_summary.csv")
    test = pd.read_csv(TABLES/"statistical_test.csv").iloc[0]

    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="Tiny", parent=styles["BodyText"], fontSize=7, leading=9))
    doc = SimpleDocTemplate(str(OUT), pagesize=landscape(A4), rightMargin=10*mm, leftMargin=10*mm, topMargin=8*mm, bottomMargin=8*mm)
    story = [Paragraph("RetailPulse | E-commerce Performance Dashboard", styles["Title"]),
             Paragraph("UCI Online Retail II • Positive sales basis • GBP (£) • Historical period 2009–2011", styles["Tiny"]), Spacer(1,4)]
    # KPI values
    kpi_map = dict(zip(kpi["KPI"], kpi["Value"] if "Value" in kpi else kpi.iloc[:,1]))
    # notebook 03 stores one-row KPI values and labels in a long format
    kpi_rows = []
    for _, row in kpi.iterrows():
        value = row.iloc[1]
        try: value = f"£{float(value):,.2f}" if "£" in str(row.iloc[0]) else f"{float(value):,.0f}"
        except Exception: value = str(value)
        kpi_rows.append([str(row.iloc[0]), value])
    kt = Table([["KPI","Observed value"]] + kpi_rows, colWidths=[75*mm,40*mm])
    kt.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#17365D")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("GRID",(0,0),(-1,-1),.3,colors.grey),("FONTSIZE",(0,0),(-1,-1),7)]))
    story += [kt, Spacer(1,5)]
    # compact top products and countries tables
    p_rows=[["Top products","Revenue (£)"]]+[[str(r.get("description",""))[:38],f"{float(r['revenue_gbp']):,.2f}"] for _,r in products.head(5).iterrows()]
    c_rows=[["Top countries","Revenue (£)"]]+[[str(r["country"]),f"{float(r['revenue_gbp']):,.2f}"] for _,r in countries.head(5).iterrows()]
    r_rows=[["RFM segment","Customers","Revenue (£)"]]+[[str(r["rfm_segment"]),f"{int(r['customers']):,}",f"{float(r['revenue_gbp']):,.2f}"] for _,r in rfm.iterrows()]
    t1=Table(p_rows,colWidths=[70*mm,30*mm]); t2=Table(c_rows,colWidths=[45*mm,30*mm]); t3=Table(r_rows,colWidths=[43*mm,25*mm,32*mm])
    for t in (t1,t2,t3):
        t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#DCE6F1")),("GRID",(0,0),(-1,-1),.3,colors.grey),("FONTSIZE",(0,0),(-1,-1),7),("VALIGN",(0,0),(-1,-1),"TOP")]))
    story += [Table([[t1,t2,t3]],colWidths=[102*mm,80*mm,100*mm]),Spacer(1,5)]
    for img in ["03_monthly_revenue.png","04_rfm_segments.png"]:
        p=FIGS/img
        if p.exists():
            story.append(Image(str(p),width=125*mm,height=62*mm))
    story.append(Paragraph(
        f"Statistical test: Mann–Whitney U, UK n={int(test['uk_n']):,}, non-UK n={int(test['nonuk_n']):,}, "
        f"p={float(test['p_value']):.4g}, rank-biserial effect={float(test['rank_biserial_effect']):.3f}. "
        "Interpretation must consider medians, effect size and the observational design. Revenue is not profit.",
        styles["Tiny"]))
    doc.build(story)
    print(f"Created data-backed report: {OUT}")

if __name__ == "__main__":
    main()
