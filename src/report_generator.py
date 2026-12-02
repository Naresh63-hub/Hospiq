"""HospitalIQ Report and Presentation Generator.

Generates:
1. HospitalIQ_Final_Report.docx: Comprehensive executive & technical Word report
   containing full RFM & K-Means mathematical depth, skewness diagnostics, K=2..8
   validation tables, ANOVA/Kruskal-Wallis proofs, Bed Occupancy & 30-Day Readmission
   profiling, dual K-Means/RFM action plans, and complete deliverables index.
2. HospitalIQ_Business_Presentation.pptx: Professional 18-slide 16:9 presentation
   for the Business Head featuring charts, segment profile tables, and financial ROI.
"""

import os
import shutil
import pandas as pd

import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

import pptx
from pptx.util import Inches as PInches, Pt as PPt
from pptx.dml.color import RGBColor as PRGBColor

FIGURE_DIR = os.path.join("reports", "figures")
REPORT_PATH = os.path.join("reports", "HospitalIQ_Final_Report.docx")
PPTX_PATH = os.path.join("reports", "HospitalIQ_Business_Presentation.pptx")


def set_cell_background(cell, fill_hex):
    """Set XML background shading for a Word table cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)


def add_styled_heading(doc, text, level):
    """Add a professionally styled heading to docx."""
    h = doc.add_heading(text, level=level)
    h.paragraph_format.keep_with_next = True
    h.paragraph_format.space_before = Pt(12)
    h.paragraph_format.space_after = Pt(4)
    run = h.runs[0]
    if level == 1:
        run.font.size = Pt(16)
        run.font.color.rgb = RGBColor(26, 54, 93)
        run.bold = True
    elif level == 2:
        run.font.size = Pt(13)
        run.font.color.rgb = RGBColor(43, 108, 176)
        run.bold = True
    elif level == 3:
        run.font.size = Pt(11)
        run.font.color.rgb = RGBColor(45, 55, 72)
        run.bold = True
    return h


def add_captioned_image(doc, img_rel_path, caption_text, width=Inches(5.8)):
    """Add centered high-resolution figure with formal caption."""
    if os.path.exists(img_rel_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(8)
        p_img.paragraph_format.space_after = Pt(2)
        run_img = p_img.add_run()
        run_img.add_picture(img_rel_path, width=width)

        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(10)
        run_cap = p_cap.add_run(f"Figure: {caption_text}")
        run_cap.font.size = Pt(9)
        run_cap.font.italic = True
        run_cap.font.color.rgb = RGBColor(100, 116, 139)


def add_formatted_table(doc, headers, rows_data, header_hex="1A365D", font_size=9.5):
    """Create a consistently styled centered Word table with zebra striping."""
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr[i].text = str(title)
        set_cell_background(hdr[i], header_hex)
        for p in hdr[i].paragraphs:
            for r in p.runs:
                r.font.color.rgb = RGBColor(255, 255, 255)
                r.font.size = Pt(font_size)
                r.bold = True

    for row_idx, rdata in enumerate(rows_data):
        row = table.add_row().cells
        bg_hex = "F7FAFC" if row_idx % 2 == 0 else "FFFFFF"
        for col_idx, val in enumerate(rdata):
            row[col_idx].text = str(val)
            set_cell_background(row[col_idx], bg_hex)
            for p in row[col_idx].paragraphs:
                for r in p.runs:
                    r.font.size = Pt(font_size)
    doc.add_paragraph()
    return table


def generate_word_report():
    """Build the comprehensive Microsoft Word Report with full analytical depth."""
    print("Generating HospitalIQ_Final_Report.docx...")
    doc = docx.Document()

    for section in doc.sections:
        section.top_margin = Inches(0.9)
        section.bottom_margin = Inches(0.9)
        section.left_margin = Inches(0.9)
        section.right_margin = Inches(0.9)

    normal_style = doc.styles["Normal"]
    normal_style.font.name = "Calibri"
    normal_style.font.size = Pt(11)
    normal_style.font.color.rgb = RGBColor(30, 41, 59)
    normal_style.paragraph_format.line_spacing = 1.15
    normal_style.paragraph_format.space_after = Pt(6)

    # ----------------------------------------------------
    # COVER PAGE
    # ----------------------------------------------------
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(72)
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_main = p_title.add_run("HOSPITALIQ: HEALTHCARE ANALYTICS & PATIENT SEGMENTATION STUDY\n")
    r_main.font.size = Pt(22)
    r_main.bold = True
    r_main.font.color.rgb = RGBColor(26, 54, 93)

    r_sub = p_title.add_run(
        "A Clinical, Behavioral, and Financial Analytics Evaluation Across Four Tertiary Hospitals in Hyderabad\n\n"
    )
    r_sub.font.size = Pt(14)
    r_sub.font.color.rgb = RGBColor(74, 85, 104)

    p_meta = doc.add_paragraph()
    p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_meta.paragraph_format.space_before = Pt(100)
    p_meta.add_run("Healthcare Data Analytics & Patient Segmentation Study\n").bold = True
    p_meta.add_run("Network Scope: 4 Tertiary Hospitals in Hyderabad, Telangana\n")
    p_meta.add_run("Location: Hyderabad, Telangana, India\n")
    p_meta.add_run("Observation Window: 22 Months (Jan 2025 – Oct 2026)\n")
    p_meta.add_run("Project Report – Data Analyst Internship Project\n\n")

    p_badge = doc.add_paragraph()
    p_badge.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_badge = p_badge.add_run(
        "Live Interactive Dashboard: https://hospiq-n.streamlit.app/\n"
        "Repository Deliverables: Notebooks (01-03), Segment Profile CSVs, Migration Chart & 18-Slide PPTX"
    )
    r_badge.font.size = Pt(10)
    r_badge.font.italic = True

    doc.add_page_break()

    # ----------------------------------------------------
    # PROJECT DECLARATION & ABSTRACT
    # ----------------------------------------------------
    add_styled_heading(doc, "Project Declaration", 1)
    doc.add_paragraph(
        "This report presents HospitalIQ – Healthcare Analytics and Patient Segmentation Study, an end-to-end "
        "analytics study designed to solve patient segmentation, data hygiene, GST taxation correction, and strategic "
        "resource allocation for a fictional Hyderabad multi-hospital network.\n\n"
        "All data cleaning, GST tax reconciliation, behavioral feature engineering, RFM quintile scoring, unsupervised "
        "K-Means clustering, longitudinal segment stability evaluation, and financial sensitivity modeling were executed "
        "programmatically and verified using 37 automated Pytest quality assurance tests (100% pass rate). All records are "
        "synthetically generated to mirror realistic clinical distributions and contain zero protected health information (PHI)."
    )

    add_styled_heading(doc, "Abstract", 1)
    doc.add_paragraph(
        "Modern multi-facility hospital networks generate vast volumes of transactional, clinical, and operational data across "
        "outpatient (OPD), inpatient (IPD), diagnostic, and billing systems. However, disparate data silos, legacy tax calculation "
        "anomalies, and unstructured free-text clinical notes frequently distort strategic resource planning. HospitalIQ resolves "
        "these challenges across 501,600 relational records spanning 4 tertiary hospitals in Hyderabad.\n\n"
        "First, a rule-based cleaning and GST audit pipeline standardized mixed date formats, imputed 7,815 missing patient ages "
        "from Date of Birth (DOB) relative to cutoff date 2026-10-31, mapped 3,357 free-text diagnoses into 10 canonical ICD-10 "
        "categories via regular expressions, removed 1,600 duplicate bills, and corrected 7,869 billing anomalies (duplicate GST "
        "levies, unlawful OPD GST, and keying outliers) without blind factor division—adjusting network revenue from a distorted "
        "gross ₹93.47 Crores to an audited net ₹61.36 Crores (-₹32.11 Crores / -34.35%).\n\n"
        "Second, 14 non-leaking patient behavioral features were engineered across 63,965 active patients over a 22-month horizon. "
        "Two complementary segmentation paradigms were built and evaluated: (1) an administrative RFM quintile model yielding 6 "
        "actionable engagement cohorts, and (2) an unsupervised K-Means clustering model (K=5) trained on log1p-normalized, "
        "standard-scaled clinical/behavioral features. K=5 satisfied all validation criteria (Elbow curve inflection, Silhouette = "
        "0.2449, Davies-Bouldin = 1.3579, minimum cluster size = 16.33% >= 5.0% threshold) and demonstrated highly significant "
        "separation (One-Way ANOVA & Kruskal-Wallis p < 0.0001) across spend (₹0 to ₹20,763), visit frequency (1.38 to 10.16), "
        "average length of stay (0.09 to 12.37 days), admission rate (4.83% to 100.0%), bed occupancy absorption (0.15% to 29.98%), "
        "and 30-day readmission rate (0.54% to 10.02%).\n\n"
        "Finally, a two-period stretch stability study tracked 53,434 common patients across two 11-month periods (34.75% retention, "
        "Adjusted Rand Index = 0.0449), paired with concrete costed actions across all K-Means clusters and RFM cohorts, a 3-tier "
        "Bear/Base/Bull ROI sensitivity model (178.0% Base ROI), pre-rendered Jupyter notebooks, an 18-slide Business Head "
        "presentation, and an 11-module interactive Streamlit portal."
    )

    # ----------------------------------------------------
    # SECTION 1: NETWORK CONTEXT
    # ----------------------------------------------------
    add_styled_heading(doc, "1. Introduction & Hyderabad Network Context", 1)
    doc.add_paragraph(
        "Hospital administrators across metropolitan healthcare clusters often manage heterogeneous patient populations uniformly, "
        "over-investing clinical coordination in episodic low-complexity visits while failing to support high-acuity surgical "
        "discharges and multi-specialty chronic care patients. This study models four interconnected Hyderabad tertiary hospitals "
        "totalling 1,250 inpatient beds:"
    )
    add_formatted_table(
        doc,
        ["Hospital ID", "Facility Name", "Location", "Beds", "Clinical Specialization Focus"],
        [
            ("H101", "CareElite Super Specialty Hospital", "Banjara Hills", "350 Beds", "Oncology, Cardiology & Complex Surgery"),
            ("H102", "MetroCare Multispecialty Hospital", "Hitec City", "280 Beds", "Emergency Trauma, Neurology & Tech Corridor OPD"),
            ("H103", "Deccan Health City Institute", "Secunderabad", "420 Beds", "Nephrology, Dialysis & High-Volume Inpatient Medicine"),
            ("H104", "CityCure General Hospital", "Kukatpally", "200 Beds", "Family Health, Pediatrics & Day Care"),
        ],
    )

    # ----------------------------------------------------
    # SECTION 2: PROBLEM STATEMENT & OBJECTIVES
    # ----------------------------------------------------
    add_styled_heading(doc, "2. Problem Statement & Research Objectives", 1)
    doc.add_paragraph(
        "Problem Statement: The four-hospital Hyderabad network applies undifferentiated patient outreach and capacity allocation "
        "while relying on billing data compromised by legacy GST double-counting and unstandardized free-text clinical notes.\n\n"
        "Structured Alignment with Study Objectives:\n"
        "1. Relational Dataset Integration: 501,600 synthetic records across Patients (65k), OPD (220k), Admissions (45k), Labs (90k), and Billing (81.6k).\n"
        "2. Data Hygiene & GST Audit: Mixed DOB parsing, regex diagnosis mapping, and transaction-level GST correction without blind 1.18 division.\n"
        "3. Feature Engineering: 14 leak-free metrics spanning Recency, Frequency, Monetary Value, Growth, Seasonality, LOS, and Readmissions.\n"
        "4. Skewness, RFM & K-Means Comparison: log1p normalization + StandardScaler; RFM quintile cohorts vs K=5 K-Means validated via Elbow & Silhouette.\n"
        "5. Full Segment Profiling: Size, revenue share, average LOS, bed occupancy contribution, 30-day readmission rate, and business names.\n"
        "6. Costed Segment Actions & 7. Longitudinal Stability: Concrete ROI-modeled actions plus 2-period cohort migration tracking (ARI).\n"
        "8. Statistical & Size Success Criteria + 9. Complete Deliverables + 10. Rigorous Methodology Selection Defense."
    )

    # ----------------------------------------------------
    # SECTION 3: TECHNOLOGY STACK
    # ----------------------------------------------------
    add_styled_heading(doc, "3. Technology Stack & System Architecture", 1)
    add_formatted_table(
        doc,
        ["Tier / Component", "Technologies Used", "Role in Pipeline"],
        [
            ("Data Engineering", "Python 3.12, Pandas 3.0, NumPy 2.4", "Vectorized relational joins, cleaning, leak-free feature windows"),
            ("Machine Learning & Stats", "Scikit-Learn 1.9, SciPy", "StandardScaler, KMeans, PCA, Random Forest, ANOVA & Kruskal-Wallis"),
            ("Visualizations", "Matplotlib 3.11, Seaborn 0.13", "High-resolution 200–300 DPI clinical & ML validation charts"),
            ("Database Storage", "SQLite 3 (hospitaliq.db)", "11 relational tables checked with PRAGMA integrity_check"),
            ("Interactive BI Web App", "Streamlit 1.67, Altair 6.3", "11-module web application with live Patient Classifier & ROI Simulator"),
            ("Quality Assurance", "Pytest 9.1", "37 automated unit & integration tests (100% pass rate)"),
            ("Executive Deliverables", "Jupyter, python-docx, python-pptx", "3 executed notebooks, Word report, 18-slide PPTX deck"),
        ],
    )

    # ----------------------------------------------------
    # SECTION 4: DATA CLEANING & GST AUDIT
    # ----------------------------------------------------
    add_styled_heading(doc, "4. Data Cleaning & Critical GST Billing Audit", 1)
    doc.add_paragraph(
        "Inspection of raw exports uncovered severe operational hygiene issues:\n"
        "• Missing Ages & Legacy Dates: 7,815 patients lacked age values; ages were imputed deterministically from mixed-format DOBs "
        "relative to study cutoff 2026-10-31.\n"
        "• Unstructured Free-Text Diagnoses: 3,357 irregular text entries (e.g., 'type2 dm unctrl', 'htn stage 2') were normalized across "
        "10 ICD-10 specialty classes using curated regex patterns.\n"
        "• Admission Date Inversions: 2,783 discharge dates preceded admission dates; sequence validation swapped/imputed stays cleanly.\n"
        "• Critical GST Double-Counting & Tax Audit: Under Indian GST law, clinical OPD consultations are 0% tax-exempt. Legacy billing "
        "software recorded Total = Base + 2 * GST (4,734 cases), applied 18% tax to exempt OPD visits (2,562 cases), included keying typos "
        "such as ₹999,999 (320 cases), and left 253 negative reversals plus 1,600 duplicate rows. Instead of blindly dividing all bills by 1.18, "
        "each row was audited deterministically and logged in billing_correction_log.csv."
    )
    add_formatted_table(
        doc,
        ["Billing Audit Metric", "Audited Value", "Operational Interpretation"],
        [
            ("Initial Raw Billing Records", "81,600 Transactions", "Contained 1,600 exact duplicates (2.0%)"),
            ("Cleaned Unique Transactions", "80,000 Transactions", "Deduplicated cleanly on transaction_id"),
            ("Gross Recorded Revenue", "₹93,46,63,018.60 (₹93.47 Cr)", "Inflated by double GST, exempt OPD tax & keying outliers"),
            ("Audited Net Corrected Revenue", "₹61,35,94,110.10 (₹61.36 Cr)", "True economic net revenue across 4 Hyderabad facilities"),
            ("Net Financial Adjustment", "-₹32,10,68,908.50 (-₹32.11 Cr)", "-34.35% downward correction protecting financial reporting"),
            ("Rule-Based Corrections Logged", "7,869 Transactions", "4,734 double GST, 2,562 exempt OPD, 320 typos, 253 negative"),
        ],
        header_hex="2B6CB0",
    )

    # ----------------------------------------------------
    # SECTION 5: EXPLORATORY DATA ANALYSIS
    # ----------------------------------------------------
    add_styled_heading(doc, "5. Exploratory Data Analysis & Facility Benchmarks", 1)
    doc.add_paragraph(
        "Exploratory analysis examined 16 demographic, financial, and clinical operational dimensions across the 22-month observation window."
    )
    add_captioned_image(doc, os.path.join(FIGURE_DIR, "eda_01_patient_age_distribution.png"), "Patient Age Distribution across Pediatric, Adult, and Geriatric Life Stages")
    doc.add_paragraph(
        "Demographic Profile: Patient age ranges from 1 to 88 years (Median = 45.0 yrs; Mean = 45.0 yrs). Geriatric/senior patients (51+) "
        "drive over 39% of encounters, explaining high tertiary chronic workload in Cardiology, Nephrology, and Internal Medicine."
    )
    add_captioned_image(doc, os.path.join(FIGURE_DIR, "eda_07_hospital_revenue_comparison.png"), "Hospital-wise Audited Revenue Contribution and Average Transaction Value")
    add_captioned_image(doc, os.path.join(FIGURE_DIR, "eda_10_monthly_revenue_trend.png"), "Network Monthly Revenue Trajectory Across 22-Month Observation Window")
    doc.add_paragraph(
        "Facility Financial Performance: Deccan Health City Institute (₹19.15 Cr / 31.2%) and CareElite Super Specialty Hospital "
        "(₹17.44 Cr / 28.4%) together generate 59.6% of audited network revenue, followed by MetroCare Multispecialty (₹15.33 Cr / 25.0%) "
        "and CityCure General Hospital (₹9.44 Cr / 15.4%). Mean transaction values remain consistent (₹7,500–₹7,900) across facilities."
    )
    add_captioned_image(doc, os.path.join(FIGURE_DIR, "eda_14_hospital_bed_occupancy_rate.png"), "Average Hospital Bed Occupancy Rates Across Network Hospitals")
    add_captioned_image(doc, os.path.join(FIGURE_DIR, "eda_15_readmission_rate_by_hospital.png"), "30-Day Hospital Readmission Rate vs 10% Clinical Benchmark")
    doc.add_paragraph(
        "Bed Occupancy & 30-Day Readmission Benchmarks: Across the 670-day window (1,250 total beds = 837,500 available bed-days), hospitals "
        "recorded 499,598 occupied inpatient bed-days (59.65% network occupancy): MetroCare led at 66.8%, CareElite at 63.9%, CityCure at "
        "58.3%, and Deccan Health City at 52.0%. This highlights 13–28 percentage points of capacity headroom below the 80% optimal "
        "utilization target. Thirty-day readmission rates ranged between 9.50% (MetroCare) and 10.06% (CareElite), hovering right on the "
        "10.0% international acute-care clinical safety threshold."
    )

    # ----------------------------------------------------
    # SECTION 6: FEATURE ENGINEERING
    # ----------------------------------------------------
    add_styled_heading(doc, "6. Non-Leaking Patient Behavioral Feature Engineering", 1)
    doc.add_paragraph(
        "To prevent target/future leakage, every feature was computed strictly over [2025-01-01, 2026-10-31] across all 63,965 active "
        "patients (patients having >=1 OPD, Admission, Lab, or Billing event). Period 1 [2025-01-01 to 2025-11-30] and Period 2 "
        "[2025-12-01 to 2026-10-31] snapshots were isolated identically for stretch stability validation:\n"
        "• Recency (recency_days): Days elapsed between cutoff (2026-10-31) and latest OPD, IPD, or Lab encounter.\n"
        "• Frequency (visit_frequency): Sum of outpatient consultations and inpatient admissions (Mean = 4.12 visits).\n"
        "• Monetary Value (monetary_total & avg_billing_value): Audited cumulative net INR spend and spend per billed transaction.\n"
        "• Clinical Acuity (admission_frequency, avg_length_of_stay, readmission_rate): Inpatient utilization, ALOS, and 30-day return burden.\n"
        "• Breadth & Dynamics (lab_utilization, department_diversity, visit_growth_rate H2 vs H1, seasonal_visit_std across quarters)."
    )

    # ----------------------------------------------------
    # SECTION 7: DEEP RFM SCORING METHODOLOGY
    # ----------------------------------------------------
    add_styled_heading(doc, "7. RFM Scoring Methodology & Operational Cohorts", 1)
    add_styled_heading(doc, "7.1 Mathematical Quintile Formulation & Tie-Breaking Design", 2)
    doc.add_paragraph(
        "Healthcare utilization displays severe discrete ties at low visit counts (1–2 visits) and zero-inflation in direct retail "
        "billing. Standard histogram binning collapses quintiles; therefore, HospitalIQ employs percentile-rank discretization "
        "(pandas rank(pct=True) followed by pd.qcut(q=5)) to guarantee balanced 20% quintiles (12,676 to 12,883 patients per bin):\n"
        "1. Recency Score (R = 1..5): Reverse percentile rank on recency_days so recent patients (1–30 days) receive R = 5 and lapsed "
        "patients (262–668 days) receive R = 1.\n"
        "2. Frequency Score (F = 1..5): Ascending rank(pct=True, method='first') on visit_frequency (OPD + IPD visits).\n"
        "3. Monetary Score (M = 1..5): Ascending rank(pct=True, method='first') on audited monetary_total.\n"
        "4. Weighted Composite Index: RFM_Score = 0.35·R + 0.35·F + 0.30·M (Observed Cohort Mean = 3.00, SD = 0.94, Median = 3.00, IQR = 2.30–3.70).\n\n"
        "Zero-Retail Billing Sensitivity & Methodological Transparency: In this network, 32,245 active patients (50.41%) recorded ₹0.00 in "
        "the retail fee-for-service ledger (representing subsidized institutional/government scheme care or unbilled camp screenings). "
        "Consequently, M-scores 1 and 2 contain exclusively ₹0.00 accounts, and M=3 transitions from ₹0.00 to ₹1,063.07 via deterministic "
        "first-order tie-breaking. This mathematical behavior motivates why K-Means (which separates clinical LOS/admission depth "
        "independently of arbitrary tie ranks) is compared against RFM in Section 8."
    )

    add_styled_heading(doc, "7.2 Exact RFM Quintile Thresholds (Observed Population Bounds)", 2)
    bounds_path = os.path.join("data", "processed", "rfm_quintile_boundaries.csv")
    if os.path.exists(bounds_path):
        bdf = pd.read_csv(bounds_path)
        b_rows = [
            (r["dimension"], int(r["score"]), f"{int(r['patient_count']):,}", f"{r['min_val']:,.2f}", f"{r['median_val']:,.2f}", f"{r['mean_val']:,.2f}", f"{r['max_val']:,.2f}")
            for _, r in bdf.iterrows()
        ]
        add_formatted_table(doc, ["RFM Dimension", "Score", "Patients", "Min", "Median", "Mean", "Max"], b_rows, font_size=8.5)

    add_styled_heading(doc, "7.3 Deterministic Cohort Rules & Full Behavioral Profiling", 2)
    add_formatted_table(
        doc,
        ["Segment Name", "Deterministic (R, F, M) Rule", "Clinical-Administrative Rationale"],
        [
            ("High-Value Active Patients", "R >= 4 AND F >= 4 AND M >= 4", "Recently active, high-frequency, top retail revenue contributors"),
            ("At-Risk Patients", "R <= 2 AND (F >= 3 OR M >= 3)", "Historically high frequency/spend but lapsed >= 139 days without recall"),
            ("Loyal Regular Patients", "R >= 3 AND F >= 3 (excluding High-Value)", "Steady chronic/recurring hospital utilizers across months"),
            ("Growing Patients", "R >= 4 AND F <= 3 AND M >= 2", "Newly engaged (< 74 days) showing multi-service expansion potential"),
            ("Low-Engagement Patients", "R <= 2 AND F <= 2 AND M <= 2", "Lapsed single-episode visitors with minimal network attachment"),
            ("Occasional Patients", "Remaining intermediate combinations", "Episodic acute walk-ins with moderate recency and 1–2 visits"),
        ],
        header_hex="2B6CB0",
        font_size=8.5,
    )

    add_captioned_image(doc, os.path.join(FIGURE_DIR, "rfm_01_segment_distribution.png"), "Patient Volume & Share Distribution across 6 RFM Cohorts")
    add_captioned_image(doc, os.path.join(FIGURE_DIR, "rfm_02_revenue_contribution.png"), "Corrected Revenue Contribution Share by RFM Cohort")
    add_captioned_image(doc, os.path.join(FIGURE_DIR, "rfm_03_kpi_comparison.png"), "Clinical, Capacity & Financial KPI Comparison Matrix across RFM Cohorts")
    add_captioned_image(doc, os.path.join(FIGURE_DIR, "rfm_04_cell_score_distribution.png"), "RFM R x F Mean Spend Grid and Composite Weighted Score Distribution")

    rfm_path = os.path.join("data", "processed", "rfm_segment_summary.csv")
    if os.path.exists(rfm_path):
        rfm_summary = pd.read_csv(rfm_path)
        r_rows = [
            (
                str(rv["rfm_segment"]),
                f"{int(rv['patient_count']):,}",
                f"{rv['patient_share_pct']:.2f}%",
                f"{rv['revenue_share_pct']:.2f}%",
                f"₹{rv['avg_monetary_value_inr']:,.0f}",
                f"{rv['avg_recency_days']:.0f}d",
                f"{rv['avg_visit_frequency']:.2f}",
                f"{rv['avg_los_days']:.2f}d",
                f"{rv.get('bed_day_share_pct', 0):.1f}%",
                f"{rv.get('bed_occupancy_pct', 0):.2f}%",
                f"{rv['readmission_rate_pct']:.2f}%",
            )
            for _, rv in rfm_summary.iterrows()
        ]
        add_formatted_table(
            doc,
            ["RFM Segment", "Patients", "Share%", "Rev%", "Avg Spend", "Recency", "Visits", "Avg LOS", "Bed Share%", "Net Bed Occ%", "30d Readm%"],
            r_rows,
            font_size=8.0,
        )
        doc.add_paragraph(
            "Key RFM Insight: 'At-Risk Patients' account for 30.52% of patients yet generate 41.08% of audited retail revenue (₹25.10 Cr) "
            "and 29.24% of inpatient bed-days—driven by high-spend surgical/episodic patients whose last visit averaged 299.8 days prior. "
            "Meanwhile, 'Loyal Regular Patients' consume 46.86% of total inpatient bed-days (27.95% of total network capacity) with the highest "
            "30-day readmission rate (5.27%), representing core chronic/inpatient workload."
        )

    # ----------------------------------------------------
    # SECTION 8: K-MEANS MACHINE LEARNING CLUSTERING
    # ----------------------------------------------------
    add_styled_heading(doc, "8. K-Means Machine Learning Clustering & Statistical Validation", 1)
    add_styled_heading(doc, "8.1 Preprocessing Pipeline, Skewness Normalization & Scaling", 2)
    doc.add_paragraph(
        "Unlike 3-dimensional RFM, unsupervised K-Means was trained over 8 holistic behavioral, clinical, and financial dimensions: "
        "recency_days, visit_frequency, monetary_total, avg_billing_value, admission_frequency, avg_length_of_stay, lab_utilization, "
        "and department_diversity.\n\n"
        "Because Euclidean distances in K-Means are heavily distorted by extreme positive skewness (monetary spend reaches ₹16.1 Lakhs; "
        "skew = 10.96) and unit scale disparities (INR vs integer counts), every feature with |skew| > 0.8 underwent log1p(x) concave "
        "compression followed by zero-mean unit-variance standardization (StandardScaler: z = (x - μ) / σ):"
    )
    skew_path = os.path.join("data", "processed", "kmeans_skewness_diagnostics.csv")
    if os.path.exists(skew_path):
        sdf = pd.read_csv(skew_path)
        s_rows = [
            (r["feature"], f"{r['skew_before']:.2f}", f"{r['skew_after']:.2f}", r["transformation"], f"{r['mean_after_log']:.3f}", f"{r['std_after_log']:.3f}")
            for _, r in sdf.iterrows()
        ]
        add_formatted_table(
            doc,
            ["Clustering Feature", "Raw Skew", "Post-log1p Skew", "Preprocessing Pipeline", "Post-Log Mean", "Post-Log SD"],
            s_rows,
            font_size=8.5,
        )

    add_styled_heading(doc, "8.2 Multi-Metric Selection of K = 5 (Elbow, Silhouette, Davies-Bouldin & Size Rules)", 2)
    doc.add_paragraph(
        "Candidate models across K = 2..8 were benchmarked across four internal validity indices plus operational cluster-size limits "
        "(15,000-patient seeded validation subsample; final fit across all 63,965 patients with n_init=20):"
    )
    kmet_path = os.path.join("data", "processed", "kmeans_k_selection_metrics.csv")
    if os.path.exists(kmet_path):
        kmdf = pd.read_csv(kmet_path)
        km_rows = [
            (
                f"K = {int(r['k'])}" + (" (Selected)" if int(r["k"]) == 5 else ""),
                f"{r['inertia']:,.1f}",
                f"{r['silhouette_score']:.4f}",
                f"{r['davies_bouldin_index']:.4f}",
                f"{r['calinski_harabasz_index']:,.1f}",
                f"{r['min_cluster_pct']:.2f}%",
                f"{r['max_cluster_pct']:.2f}%",
            )
            for _, r in kmdf.iterrows()
        ]
        add_formatted_table(
            doc,
            ["K", "Inertia (WCSS)", "Silhouette", "Davies-Bouldin", "Calinski-Harabasz", "Min Share%", "Max Share%"],
            km_rows,
            header_hex="2B6CB0",
            font_size=8.5,
        )
    doc.add_paragraph(
        "Why K = 5 Was Selected Over K = 2 and K = 6:\n"
        "• Although K = 2 yields a marginally higher Silhouette (0.2481 vs 0.2449), it collapses 63,965 patients into a crude binary split "
        "(retail payers vs non-retail/subsidized accounts; Davies-Bouldin = 1.7047) that mixes complex 12-day surgeries with 1-day checkups.\n"
        "• K = 5 marks the structural Elbow knee (Inertia drops sharply from 391,062 -> 249,333, flattening thereafter), achieves a local "
        "Silhouette peak (0.2449), cuts Davies-Bouldin by 20% down to 1.3579, and strictly satisfies the >=5.0% minimum segment size rule "
        "(smallest cluster = 16.33%, 3.2x above threshold) while isolating five clinically distinct hospital workflows."
    )

    add_captioned_image(doc, os.path.join(FIGURE_DIR, "kmeans_elbow_curve.png"), "K-Means Inertia Elbow Curve across K=2..8")
    add_captioned_image(doc, os.path.join(FIGURE_DIR, "kmeans_silhouette_scores.png"), "Silhouette Score Analysis across K=2..8")

    add_styled_heading(doc, "8.3 Comprehensive Cluster Profiles (Size, Revenue, LOS, Bed Occupancy & 30d Readmissions)", 2)
    prof_path = os.path.join("data", "processed", "segment_profiles.csv")
    if os.path.exists(prof_path):
        prof_df = pd.read_csv(prof_path)
        k_rows = [
            (
                f"C{int(rv['cluster_id'])}: {rv['cluster_name']}",
                f"{int(rv['patient_count']):,}",
                f"{rv['patient_share_pct']:.2f}%",
                f"{rv['revenue_share_pct']:.2f}%",
                f"₹{rv['avg_monetary_inr']:,.0f}",
                f"{rv['avg_visit_frequency']:.2f}",
                f"{rv['avg_los_days']:.2f}d",
                f"{rv.get('bed_day_share_pct', 0):.2f}%",
                f"{rv.get('bed_occupancy_pct', 0):.2f}%",
                f"{rv['readmission_rate_pct']:.2f}%",
            )
            for _, rv in prof_df.iterrows()
        ]
        add_formatted_table(
            doc,
            ["Business Segment Name", "Patients", "Base%", "Rev%", "Avg Spend", "Visits", "Avg LOS", "Bed Share%", "Net Bed Occ%", "30d Readm%"],
            k_rows,
            header_hex="1A365D",
            font_size=8.0,
        )
    doc.add_paragraph(
        "Clinical & Financial Interpretation of Zero-Retail-Spend Clusters (C3 & C4): Roughly half of network encounters reflect "
        "institutional/government-scheme reimbursement or unbilled preventive screenings rather than retail cash/insurance bills. Crucially, "
        "K-Means still cleanly separates Subsidized / Institutional Inpatient Care (C4: 100% admitted, 11.67-day ALOS, 9.76% 30-day "
        "readmission, absorbing 50.26% of all network bed-days / 29.98% of network bed capacity!) from Lapsed / Low-Utilization General "
        "Ambulatory visits (C3: 0.09-day ALOS, 0.25% bed-day share). High-Acuity Surgical Care (C1) drives 48.32% of bed-days + 37.53% of "
        "retail revenue with the highest 30-day readmission rate (10.02%), while High-Value Episodic Ambulatory (C0) produces 49.23% of retail revenue."
    )

    add_styled_heading(doc, "8.4 Dimensionality Reduction (PCA), Radar Profiles & Feature Importance", 2)
    add_captioned_image(doc, os.path.join(FIGURE_DIR, "kmeans_pca_2d_projection.png"), "2D Principal Component Analysis (PCA) Cluster Orthogonal Projection (40.0% Variance)")
    add_captioned_image(doc, os.path.join(FIGURE_DIR, "kmeans_cluster_radar_profiles.png"), "Multi-Dimensional Behavioral Radar Signatures across 6 Standardized KPIs")
    add_captioned_image(doc, os.path.join(FIGURE_DIR, "kmeans_feature_importance.png"), "Random Forest Gini Feature Importance Driving K-Means Cluster Separation")

    fi_path = os.path.join("data", "processed", "kmeans_feature_importance.csv")
    if os.path.exists(fi_path):
        fi_df = pd.read_csv(fi_path)
        fi_rows = [(r["feature"], f"{r['importance_pct']:.2f}%") for _, r in fi_df.iterrows()]
        add_formatted_table(doc, ["Feature Driver", "Random Forest Gini Importance (%)"], fi_rows, header_hex="2B6CB0", font_size=9.0)

    doc.add_paragraph(
        "Explainability Summary: PCA compresses 40.0% of total behavioral variance into two orthogonal clinical axes: PC1 (22.2%, Clinical "
        "Acuity & Inpatient LOS) and PC2 (17.8%, Ambulatory Multi-Specialty Engagement). Random Forest surrogate classification confirms that "
        "monetary_total (20.10%), avg_length_of_stay (20.01%), and admission_frequency (18.19%) account for 58.3% of boundary separation."
    )

    add_captioned_image(doc, os.path.join(FIGURE_DIR, "kmeans_04_distinguishing_kpis.png"), "Demonstration of Statistically Meaningful Distinctions Across 4 Core KPIs")
    add_captioned_image(doc, os.path.join(FIGURE_DIR, "kmeans_vs_rfm_comparison.png"), "Cross-Tabulation Matrix: K-Means Machine Learning Clusters vs RFM Segments")

    hypo_path = os.path.join("data", "processed", "statistical_hypothesis_tests.csv")
    if os.path.exists(hypo_path):
        add_styled_heading(doc, "8.5 Inferential Statistical Hypothesis Testing (ANOVA & Kruskal-Wallis)", 2)
        doc.add_paragraph(
            "Both parametric One-Way ANOVA and distribution-free Kruskal-Wallis H-tests confirm highly significant inter-cluster divergence "
            "(p < 0.0001 across all four core clinical and financial KPIs, definitively satisfying Objective #8):"
        )
        hypo_df = pd.read_csv(hypo_path)
        h_rows = [
            (str(hr["kpi_label"]), f"{hr['anova_f_stat']:,.1f}", str(hr["anova_p_val_str"]), f"{hr['kruskal_h_stat']:,.1f}", str(hr["statistical_significance"]))
            for _, hr in hypo_df.iterrows()
        ]
        add_formatted_table(
            doc,
            ["Clinical / Financial KPI", "ANOVA F-Stat", "ANOVA p-val", "Kruskal-Wallis H", "Statistical Conclusion"],
            h_rows,
            header_hex="2B6CB0",
            font_size=8.5,
        )

    add_styled_heading(doc, "8.6 Rationale for Choosing Final K-Means Segmentation Over RFM", 2)
    doc.add_paragraph(
        "K-Means clustering (K=5) is selected as HospitalIQ's primary strategic segmentation architecture, while RFM cohorts are retained "
        "as a complementary tactical outreach layer:\n"
        "1. Clinical Acuity & Capacity Blindness in RFM: RFM compresses patients into 3 retail dimensions (R, F, M), making it blind to "
        "hospital bed occupancy, 30-day readmission risk, and multi-department complexity. Cross-tabulation confirms RFM 'Loyal Regular "
        "Patients' span three totally distinct clinical groups (C1 Surgeries, C2 Chronic Outpatients, C4 Subsidized Inpatients).\n"
        "2. Separation of Unbilled / Institutional Inpatients: K-Means isolates C4 (19.63% of patients consuming 50.26% of all hospital "
        "bed-days at 11.67d ALOS) even when fee-for-service revenue is ₹0—critical for bed capacity planning.\n"
        "3. Superior Balance & Statistical Separation: All 5 K-Means clusters fall smoothly between 16.33% and 23.09% (over 3x the 5% floor), "
        "with F-statistics from 1,471 to 21,514 (p < 0.0001). Limitation noted: Silhouette = 0.2449 indicates realistic soft boundaries along "
        "the ambulatory continuum, and institutional scheme reimbursement ledgers should be linked to C3/C4 before capitation pricing."
    )

    # ----------------------------------------------------
    # SECTION 9: LONGITUDINAL STABILITY ANALYSIS
    # ----------------------------------------------------
    add_styled_heading(doc, "9. Longitudinal Segment Stability Analysis (Stretch Goal)", 1)
    doc.add_paragraph(
        "To evaluate longitudinal robustness, the 22-month dataset was split into two non-overlapping 11-month periods:\n"
        "• Period 1 (Baseline Window): 2025-01-01 to 2025-11-30 (58,895 active patients)\n"
        "• Period 2 (Validation Window): 2025-12-01 to 2026-10-31 (58,504 active patients)\n\n"
        "Tracking the 53,434 patients observed across both windows produced an overall segment retention rate of 34.75%, a longitudinal "
        "migration rate of 65.25%, and an Adjusted Rand Index (ARI) of 0.0449."
    )
    add_captioned_image(doc, os.path.join(FIGURE_DIR, "segment_migration_heatmap.png"), "Segment Migration Chart (Period 1 Baseline -> Period 2 Evolution %)")
    doc.add_paragraph(
        "Clinical Interpretation of Transition Probabilities:\n"
        "1. Post-Episode Migration of High-Value Patients: Only 26.1% remained High-Value Active; 39.3% transitioned into Loyal Regular "
        "maintenance while 25.1% drifted into At-Risk following surgical recovery.\n"
        "2. Highest Stability in Chronic Loyal Care: Loyal Regular Patients demonstrated the highest retention (46.3%), confirming "
        "the sticky multi-quarter retention of Diabetes/Cardiology outpatient management.\n"
        "3. Growing Cohort Churn Vulnerability: 32.2% of newly acquired Growing Patients slipped into At-Risk in Period 2, underscoring the "
        "urgency of 90-day onboarding and preventive recall."
    )

    # ----------------------------------------------------
    # SECTION 10: BUSINESS RECOMMENDATIONS & SENSITIVITY
    # ----------------------------------------------------
    add_styled_heading(doc, "10. Concrete Segment Actions, Cost Estimates & ROI Sensitivity", 1)
    add_styled_heading(doc, "10.1 Final K-Means Cluster Strategic Actions (Target Alignment)", 2)
    km_rec_path = os.path.join("data", "processed", "kmeans_business_recommendations.csv")
    if os.path.exists(km_rec_path):
        krdf = pd.read_csv(km_rec_path)
        kr_rows = [
            (
                f"C{int(r['cluster_id'])}: {r['cluster_name']}",
                r["recommended_action"].split(":")[0],
                f"₹{r['estimated_cost_inr']/1e5:.1f}L",
                f"₹{r['expected_benefit_inr']/1e5:.1f}L ({r['roi_pct']:.0f}% ROI)",
                r["target_value"],
            )
            for _, r in krdf.iterrows()
        ]
        add_formatted_table(
            doc,
            ["Final K-Means Cluster", "Concrete Strategic Action", "Est. Cost", "Expected Benefit (ROI)", "Measurable Target KPI"],
            kr_rows,
            header_hex="1A365D",
            font_size=8.0,
        )

    add_styled_heading(doc, "10.2 Operational RFM Outreach Playbooks (Frontline Execution)", 2)
    rec_path = os.path.join("data", "processed", "business_recommendations.csv")
    if os.path.exists(rec_path):
        rec_df = pd.read_csv(rec_path)
        for _, r in rec_df.iterrows():
            p_h = doc.add_paragraph()
            p_h.add_run(f"RFM Cohort {r['segment_id']}: {r['segment_name']}").bold = True
            doc.add_paragraph(
                f"• Operational Challenge: {r['business_problem']}\n"
                f"• Recommended Action: {r['recommended_action']}\n"
                f"• Financial Estimate: Cost ₹{r['estimated_cost_inr']:,} | Expected Benefit ₹{r['expected_benefit_inr']:,} | Horizon: {r['implementation_period']}\n"
                f"• Measurable Target: {r['measurement_kpi']} -> {r['target_value']}\n"
                f"• Ethical & Clinical Guardrail: {r['clinical_safeguards']}"
            )

    scen_path = os.path.join("data", "processed", "scenario_financial_modeling.csv")
    if os.path.exists(scen_path):
        add_styled_heading(doc, "10.3 Executive Financial Sensitivity Analysis (Bear / Base / Bull)", 2)
        add_captioned_image(doc, os.path.join(FIGURE_DIR, "scenario_financial_analysis.png"), "Executive Financial Sensitivity Analysis across Bear, Base, and Bull Scenarios")
        scen_df = pd.read_csv(scen_path)
        s_rows = [
            (
                str(sr["scenario"]),
                f"{int(sr['adoption_rate_pct'])}%",
                f"₹{sr['total_cost_inr']/1e5:.1f} Lakhs",
                f"₹{sr['expected_benefit_inr']/1e5:.1f} Lakhs",
                f"+₹{sr['net_annual_benefit_inr']/1e5:.1f} Lakhs",
                f"{sr['roi_pct']:.1f}% ({int(sr['bed_days_freed']):,} bed-days)",
            )
            for _, sr in scen_df.iterrows()
        ]
        add_formatted_table(
            doc,
            ["Planning Scenario", "Adoption %", "Investment", "Expected Benefit", "Net Return", "ROI & Capacity Saved"],
            s_rows,
            header_hex="2B6CB0",
            font_size=8.5,
        )

    # ----------------------------------------------------
    # SECTION 11: QUALITY ASSURANCE
    # ----------------------------------------------------
    add_styled_heading(doc, "11. Automated Quality Assurance & Compliance Audit", 1)
    doc.add_paragraph(
        "All code paths, cleaning rules, statistical tests, and cluster thresholds were verified using an automated 37-test Pytest suite "
        "(100% pass rate):\n"
        "✓ Transaction-level GST audit reconciliation (₹93.47 Cr -> ₹61.36 Cr; zero blind 1.18 division).\n"
        "✓ 100% referential integrity, 0 missing patient ages, 0 inverted admission dates.\n"
        "✓ Strict temporal boundary [2025-01-01, 2026-10-31] preventing future data leakage.\n"
        "✓ RFM segment shares sum to 100.0%; every K-Means cluster strictly >= 5.0% (range: 16.33% to 23.09%).\n"
        "✓ ANOVA & Kruskal-Wallis p < 0.0001 verified across core clinical & financial KPIs.\n"
        "✓ Full SQLite database export (hospitaliq.db) verified via PRAGMA integrity_check."
    )

    # ----------------------------------------------------
    # SECTION 12: COMPLETE DELIVERABLES INDEX
    # ----------------------------------------------------
    add_styled_heading(doc, "12. Complete Deliverables & Repository Index", 1)
    add_formatted_table(
        doc,
        ["Required Deliverable", "Location in Repository", "Description & Verification Status"],
        [
            ("Project Notebooks (Workbooks)", "notebooks/01_data_generation_cleaning.ipynb, 02_eda_feature_engineering.ipynb, 03_rfm_kmeans_clustering.ipynb", "Executed Jupyter workbooks with inline tables, skewness logs & charts (also in submission/)"),
            ("Segment Profile Table", "segment_profiles.csv, data/processed/segment_profiles.csv & rfm_segment_summary.csv", "Full profiles with Size, Revenue %, Avg LOS, Bed Occupancy %, and 30d Readmission %"),
            ("Segment Migration Chart", "segment_migration_chart.png & reports/figures/segment_migration_heatmap.png", "Two-period P1 -> P2 cohort transition heatmap (53,434 common patients; ARI 0.0449)"),
            ("Business Head Presentation", "HospitalIQ_Business_Presentation.pptx (root, reports/, submission/)", "18-slide 16:9 strategy deck with empirical tables, charts & 3-tier ROI"),
            ("Comprehensive Word Report", "HospitalIQ_Final_Report.docx (root, reports/, submission/)", "This publication-grade technical & executive document"),
            ("Live Web BI Application", "https://hospiq-n.streamlit.app/ (dashboard/app.py)", "11-module interactive web app hosted on Streamlit Community Cloud"),
            ("Source Repository Artifacts", "src/, tests/, dashboard/, data/processed/", "Complete modular Python pipeline, 37 Pytest QA tests, figures & submission/ package"),
        ],
        header_hex="1A365D",
        font_size=8.5,
    )

    # ----------------------------------------------------
    # SECTION 13: LIMITATIONS & CONCLUSION
    # ----------------------------------------------------
    add_styled_heading(doc, "13. Limitations & Conclusion", 1)
    doc.add_paragraph(
        "Limitations: (1) Synthetic dataset generation calibrated to Hyderabad healthcare dynamics cannot replace live HL7/FHIR EHR "
        "streams; (2) Regex ICD-10 normalization captures major specialties cleanly but omits granular multi-morbidity sub-phenotyping; "
        "(3) Institutional/scheme billing for C3/C4 patients appears as ₹0 retail spend until TPA claims ledgers are joined; and "
        "(4) Segment migration cannot separate clinical recovery from care sought outside the four hospitals.\n\n"
        "Conclusion: HospitalIQ transforms 501,600 fragmented healthcare records into an audited, statistically proven, clinically ethical "
        "segmentation platform capable of delivering ₹109.5 Lakhs in Base Case net annual value (178.0% ROI) and freeing ~8,400 inpatient bed-days."
    )

    os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)
    doc.save(REPORT_PATH)
    shutil.copy(REPORT_PATH, os.path.basename(REPORT_PATH))
    if os.path.exists("submission"):
        shutil.copy(REPORT_PATH, os.path.join("submission", os.path.basename(REPORT_PATH)))
    print(f"HospitalIQ Final Word Report saved successfully: {REPORT_PATH}, root, and submission/")
    return REPORT_PATH


def generate_business_presentation():
    """Build the professional 18-slide Business Head PowerPoint presentation."""
    print("Generating HospitalIQ_Business_Presentation.pptx...")
    prs = pptx.Presentation()
    prs.slide_width = PInches(13.333)
    prs.slide_height = PInches(7.5)
    blank_layout = prs.slide_layouts[6]

    def add_header(slide, title_text, category="HOSPITALIQ HEALTHCARE ANALYTICS"):
        shape = slide.shapes.add_shape(pptx.enum.shapes.MSO_SHAPE.RECTANGLE, 0, 0, PInches(13.333), PInches(1.05))
        shape.fill.solid()
        shape.fill.fore_color.rgb = PRGBColor(26, 54, 93)
        shape.line.color.rgb = PRGBColor(26, 54, 93)

        tx_box = slide.shapes.add_textbox(PInches(0.8), PInches(0.1), PInches(11.7), PInches(0.88))
        tf = tx_box.text_frame
        tf.word_wrap = True
        p_cat = tf.paragraphs[0]
        p_cat.text = category.upper()
        p_cat.font.size = PPt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = PRGBColor(144, 205, 244)

        p_title = tf.add_paragraph()
        p_title.text = title_text
        p_title.font.size = PPt(20)
        p_title.font.bold = True
        p_title.font.color.rgb = PRGBColor(255, 255, 255)

    def add_bullet_list(slide, left, top, width, height, items, title_size=14, body_size=13, space_after=10):
        tb = slide.shapes.add_textbox(PInches(left), PInches(top), PInches(width), PInches(height))
        tf = tb.text_frame
        tf.word_wrap = True
        for idx, (b_title, b_desc) in enumerate(items):
            p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
            p.space_after = PPt(space_after)
            r1 = p.add_run()
            r1.text = b_title + " "
            r1.font.bold = True
            r1.font.size = PPt(title_size)
            r1.font.color.rgb = PRGBColor(26, 54, 93)
            r2 = p.add_run()
            r2.text = b_desc
            r2.font.size = PPt(body_size)
            r2.font.color.rgb = PRGBColor(45, 55, 72)

    # SLIDE 1: TITLE
    s1 = prs.slides.add_slide(blank_layout)
    bg = s1.shapes.add_shape(pptx.enum.shapes.MSO_SHAPE.RECTANGLE, 0, 0, PInches(13.333), PInches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = PRGBColor(26, 54, 93)
    bg.line.color.rgb = PRGBColor(26, 54, 93)

    tb = s1.shapes.add_textbox(PInches(1.1), PInches(1.9), PInches(11.1), PInches(3.8))
    tf = tb.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = "HospitalIQ: Healthcare Analytics &\nPatient Segmentation Study"
    p1.font.size = PPt(36)
    p1.font.bold = True
    p1.font.color.rgb = PRGBColor(255, 255, 255)

    p2 = tf.add_paragraph()
    p2.text = "Executive Strategy Briefing Across 4 Tertiary Hospitals in Hyderabad (501,600 Records)"
    p2.font.size = PPt(18)
    p2.font.color.rgb = PRGBColor(190, 227, 248)
    p2.space_before = PPt(16)

    p3 = tf.add_paragraph()
    p3.text = "RFM Behavioral Cohorts | Unsupervised K-Means (K=5) | Longitudinal Stability | 178% Projected Base ROI"
    p3.font.size = PPt(14)
    p3.font.color.rgb = PRGBColor(226, 232, 240)
    p3.space_before = PPt(28)

    # SLIDE 2: BUSINESS PROBLEM
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Executive Context & Network Challenges", "Problem Statement")
    add_bullet_list(
        s2, 0.8, 1.35, 11.7, 5.6,
        [
            ("• Undifferentiated Patient Management:", "Treating chronic patients, major surgeries, and walk-ins identically wastes outreach capacity and fails to support high-acuity discharges."),
            ("• Systemic GST & Billing Distortion:", "Legacy billing engines counted GST twice and illegally taxed exempt OPD visits, overstating revenue by ₹32.11 Crores (-34.35%)."),
            ("• Capacity & Readmission Imbalance:", "Hospital bed occupancy stands at 52.0%–66.8% (below the 80% target) while 30-day readmissions sit near 9.5%–10.1%."),
            ("• HospitalIQ Goal:", "Clean 501,600 relational records, validate K=5 operational segments, prove statistical divergence, and deliver costed actions."),
        ],
        title_size=16, body_size=15, space_after=16,
    )

    # SLIDE 3: DATASET ARCHITECTURE
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "501,600-Record Multi-Hospital Relational Architecture", "Data Foundation")
    add_bullet_list(
        s3, 0.8, 1.35, 11.7, 5.6,
        [
            ("✔ Patients Master (65,000 Rows):", "Demographics, mixed DOB formats (7,815 ages imputed cleanly to 2026-10-31 cutoff)."),
            ("✔ OPD Visits (220,000 Rows):", "8 medical departments, 60 physicians; 3,357 irregular text notes normalized into 10 ICD-10 classes."),
            ("✔ Inpatient Admissions (45,000 Rows):", "Length of stay (499,598 occupied bed-days), 2,783 date inversions corrected, 30-day readmission flags."),
            ("✔ Laboratory Tests (90,000 Rows):", "Pathology, Biochemistry, Radiology, Microbiology diagnostic utilization."),
            ("✔ Billing Transactions (81,600 -> 80,000 Cleaned):", "Rule-based GST audit without blind factor division across 4 Hyderabad facilities."),
        ],
        title_size=15, body_size=14, space_after=14,
    )

    # SLIDE 4: GST AUDIT & RECONCILIATION
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Data Hygiene & Rule-Based GST Tax Audit", "Financial Integrity")
    add_bullet_list(
        s4, 0.8, 1.4, 6.1, 5.4,
        [
            ("• No Blind 1.18 Division:", "Every row inspected individually on Base, GST, Total, and Service Type."),
            ("• GST Double-Count Fixed (4,734):", "Detected Total = Base + 2*GST legacy formula bug and restored exact Base + GST."),
            ("• Exempt OPD Tax Removed (2,562):", "Zeroed unlawful 18% GST on statutory tax-exempt OPD consultations."),
            ("• Keying Outliers & Refunds (573):", "Fixed ₹999,999 typos (320) and isolated negative reversals (253)."),
        ],
        title_size=14, body_size=13, space_after=14,
    )
    box4 = s4.shapes.add_shape(pptx.enum.shapes.MSO_SHAPE.ROUNDED_RECTANGLE, PInches(7.2), PInches(1.5), PInches(5.3), PInches(5.0))
    box4.fill.solid()
    box4.fill.fore_color.rgb = PRGBColor(235, 248, 255)
    box4.line.color.rgb = PRGBColor(190, 227, 248)
    tb_b4 = s4.shapes.add_textbox(PInches(7.45), PInches(1.75), PInches(4.8), PInches(4.5))
    tf_b4 = tb_b4.text_frame
    tf_b4.word_wrap = True
    p0 = tf_b4.paragraphs[0]
    p0.text = "AUDITED FINANCIAL IMPACT"
    p0.font.size = PPt(14)
    p0.font.bold = True
    p0.font.color.rgb = PRGBColor(43, 108, 176)
    p0.space_after = PPt(10)
    for lbl, val in [
        ("Gross Reported Revenue:", "₹93.47 Crores"),
        ("Audited Net Revenue:", "₹61.36 Crores"),
        ("Downward Adjustment:", "-₹32.11 Crores (-34.35%)"),
        ("Logged Corrections:", "7,869 Rows (Full Audit Trail)"),
    ]:
        p = tf_b4.add_paragraph()
        p.space_after = PPt(8)
        r1 = p.add_run()
        r1.text = lbl + "\n"
        r1.font.size = PPt(12)
        r2 = p.add_run()
        r2.text = val
        r2.font.size = PPt(16)
        r2.font.bold = True
        r2.font.color.rgb = PRGBColor(26, 54, 93)

    # SLIDE 5: EDA REVENUE & CAPACITY
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Facility Revenue Share & Bed Occupancy Benchmarks", "Exploratory Findings")
    if os.path.exists(os.path.join(FIGURE_DIR, "eda_07_hospital_revenue_comparison.png")):
        s5.shapes.add_picture(os.path.join(FIGURE_DIR, "eda_07_hospital_revenue_comparison.png"), PInches(0.6), PInches(1.4), PInches(5.9))
    if os.path.exists(os.path.join(FIGURE_DIR, "eda_14_hospital_bed_occupancy_rate.png")):
        s5.shapes.add_picture(os.path.join(FIGURE_DIR, "eda_14_hospital_bed_occupancy_rate.png"), PInches(6.8), PInches(1.4), PInches(5.9))

    # SLIDE 6: FEATURE ENGINEERING
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "14 Non-Leaking Behavioral & Clinical Features (n = 63,965)", "Feature Engineering")
    add_bullet_list(
        s6, 0.8, 1.35, 11.7, 5.6,
        [
            ("✔ Temporal Boundary:", "Strict observation cutoff 2026-10-31 prevents future data leakage across all 63,965 active patients."),
            ("✔ Utilization & Recency:", "Recency days, OPD visit count, inpatient admission frequency, combined visit frequency."),
            ("✔ Audited Financials:", "Cumulative corrected net spend (₹) and average expenditure per transaction."),
            ("✔ Clinical Acuity & Safety:", "Total inpatient bed-days, mean Length of Stay (LOS), and 30-day readmission rate (%)."),
            ("✔ Complexity & Dynamics:", "Lab test volume, department diversity, H2 vs H1 visit growth rate, and quarterly seasonality."),
        ],
        title_size=14, body_size=13, space_after=12,
    )

    # SLIDE 7: RFM SCORING METHODOLOGY & QUINTILES
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "RFM Quintile Methodology & Composite Spend Dynamics", "RFM Scoring Depth")
    if os.path.exists(os.path.join(FIGURE_DIR, "rfm_04_cell_score_distribution.png")):
        s7.shapes.add_picture(os.path.join(FIGURE_DIR, "rfm_04_cell_score_distribution.png"), PInches(0.6), PInches(1.35), PInches(12.1))
    tb7 = s7.shapes.add_textbox(PInches(0.8), PInches(5.85), PInches(11.7), PInches(1.2))
    tf7 = tb7.text_frame
    tf7.word_wrap = True
    p7 = tf7.paragraphs[0]
    p7.text = (
        "Methodology: Rank-percentile quintiles (1–5) on Recency (1–30d = R5), Frequency (6–191 visits = F5), and Monetary; weighted composite = 0.35·R + 0.35·F + 0.30·M (Mean 3.00). "
        "Note: 50.4% of patients carry ₹0 retail billing (subsidized/scheme visits), compressing M-scores 1–3."
    )
    p7.font.size = PPt(12)

    # SLIDE 8: RFM SEGMENTS & REVENUE
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "RFM Behavioral Cohorts: At-Risk Holds 41.1% of Retail Revenue", "RFM Segmentation")
    if os.path.exists(os.path.join(FIGURE_DIR, "rfm_01_segment_distribution.png")):
        s8.shapes.add_picture(os.path.join(FIGURE_DIR, "rfm_01_segment_distribution.png"), PInches(0.6), PInches(1.4), PInches(6.2))
    if os.path.exists(os.path.join(FIGURE_DIR, "rfm_02_revenue_contribution.png")):
        s8.shapes.add_picture(os.path.join(FIGURE_DIR, "rfm_02_revenue_contribution.png"), PInches(6.9), PInches(1.4), PInches(5.8))

    # SLIDE 9: K-MEANS PREPROCESSING & K SELECTION
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "K-Means Skewness Normalization & K=2..8 Model Selection", "Machine Learning Depth")
    if os.path.exists(os.path.join(FIGURE_DIR, "kmeans_elbow_curve.png")):
        s9.shapes.add_picture(os.path.join(FIGURE_DIR, "kmeans_elbow_curve.png"), PInches(0.6), PInches(1.35), PInches(5.9))
    if os.path.exists(os.path.join(FIGURE_DIR, "kmeans_silhouette_scores.png")):
        s9.shapes.add_picture(os.path.join(FIGURE_DIR, "kmeans_silhouette_scores.png"), PInches(6.8), PInches(1.35), PInches(5.9))
    tb9 = s9.shapes.add_textbox(PInches(0.8), PInches(5.3), PInches(11.7), PInches(1.7))
    tf9 = tb9.text_frame
    tf9.word_wrap = True
    p9 = tf9.paragraphs[0]
    p9.text = (
        "Why K=5 Over K=2: Log1p reduced monetary skewness from 10.96 -> 0.21 and visit skewness from 8.89 -> 0.30 prior to StandardScaler. "
        "K=2 (Sil 0.2481, DB 1.705) merely separates cash payers vs scheme accounts. K=5 hits the Elbow knee (Inertia 249,333), maintains "
        "Silhouette = 0.2449, lowers Davies-Bouldin by 20% to 1.358, and keeps all segments >= 16.33% (strictly >= 5%)."
    )
    p9.font.size = PPt(13)

    # SLIDE 10: K-MEANS SEGMENT PROFILE TABLE (OBJECTIVE 5 KPIs!)
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "Final Segment Profile Table (All Core & Capacity KPIs)", "Segment Profiling")
    prof_path = os.path.join("data", "processed", "segment_profiles.csv")
    if os.path.exists(prof_path):
        pdf = pd.read_csv(prof_path)
        rows = len(pdf) + 1
        cols = 8
        tbl_shape = s10.shapes.add_table(rows, cols, PInches(0.5), PInches(1.4), PInches(12.3), PInches(4.3))
        tbl = tbl_shape.table
        headers = ["Segment (K=5)", "Patients", "Base %", "Rev %", "Spend", "Avg LOS", "Bed Share%", "30d Readm%"]
        for j, h in enumerate(headers):
            c = tbl.cell(0, j)
            c.text = h
            c.fill.solid()
            c.fill.fore_color.rgb = PRGBColor(26, 54, 93)
            for r in c.text_frame.paragraphs[0].runs:
                r.font.size = PPt(11)
                r.font.bold = True
                r.font.color.rgb = PRGBColor(255, 255, 255)
        for i, (_, row_v) in enumerate(pdf.iterrows(), start=1):
            vals = [
                f"C{int(row_v['cluster_id'])}: {row_v['cluster_name']}",
                f"{int(row_v['patient_count']):,}",
                f"{row_v['patient_share_pct']:.2f}%",
                f"{row_v['revenue_share_pct']:.2f}%",
                f"₹{row_v['avg_monetary_inr']:,.0f}",
                f"{row_v['avg_los_days']:.2f}d",
                f"{row_v.get('bed_day_share_pct', 0):.1f}%",
                f"{row_v['readmission_rate_pct']:.2f}%",
            ]
            for j, val in enumerate(vals):
                c = tbl.cell(i, j)
                c.text = val
                c.fill.solid()
                c.fill.fore_color.rgb = PRGBColor(247, 250, 252) if i % 2 == 1 else PRGBColor(255, 255, 255)
                for r in c.text_frame.paragraphs[0].runs:
                    r.font.size = PPt(10.5)
                    r.font.color.rgb = PRGBColor(30, 41, 59)
    tb10 = s10.shapes.add_textbox(PInches(0.6), PInches(6.0), PInches(12.1), PInches(1.0))
    tf10 = tb10.text_frame
    tf10.word_wrap = True
    p10 = tf10.paragraphs[0]
    p10.text = "Key Insight: C1 & C4 are 100% admitted cohorts absorbing 98.58% of all occupied inpatient bed-days (48.3% + 50.3%); C0 generates 49.2% of retail revenue."
    p10.font.size = PPt(12.5)
    p10.font.bold = True
    p10.font.color.rgb = PRGBColor(43, 108, 176)

    # SLIDE 11: DISTINGUISHING KPIS
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Clear Separation Across 4 Key Performance Indicators", "KPI Validation")
    if os.path.exists(os.path.join(FIGURE_DIR, "kmeans_04_distinguishing_kpis.png")):
        s11.shapes.add_picture(os.path.join(FIGURE_DIR, "kmeans_04_distinguishing_kpis.png"), PInches(0.9), PInches(1.3), PInches(11.4))

    # SLIDE 12: PCA & HYPOTHESIS TESTING
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "2D PCA Projection & Inferential Proof (p < 0.0001)", "Statistical Validation")
    if os.path.exists(os.path.join(FIGURE_DIR, "kmeans_pca_2d_projection.png")):
        s12.shapes.add_picture(os.path.join(FIGURE_DIR, "kmeans_pca_2d_projection.png"), PInches(0.6), PInches(1.35), PInches(6.5))
    box12 = s12.shapes.add_shape(pptx.enum.shapes.MSO_SHAPE.ROUNDED_RECTANGLE, PInches(7.35), PInches(1.35), PInches(5.3), PInches(5.4))
    box12.fill.solid()
    box12.fill.fore_color.rgb = PRGBColor(235, 248, 255)
    box12.line.color.rgb = PRGBColor(190, 227, 248)
    add_bullet_list(
        s12, 7.55, 1.55, 4.9, 5.0,
        [
            ("ANOVA & Kruskal (p < 0.0001):", "All 4 primary KPIs reject H0 cleanly:"),
            ("• Length of Stay:", "F = 1,471.1 | Kruskal H = 53,390.5"),
            ("• Total Patient Spend:", "F = 2,000.4 | Kruskal H = 47,068.9"),
            ("• Visit Frequency:", "F = 5,344.2 | Kruskal H = 33,120.9"),
            ("• Inpatient Admissions:", "F = 21,513.5 | Kruskal H = 53,024.9"),
        ],
        title_size=13, body_size=12, space_after=10,
    )

    # SLIDE 13: RADAR & GINI IMPORTANCE
    s13 = prs.slides.add_slide(blank_layout)
    add_header(s13, "Radar Signatures & Random Forest Gini Feature Importance", "ML Explainability")
    if os.path.exists(os.path.join(FIGURE_DIR, "kmeans_cluster_radar_profiles.png")):
        s13.shapes.add_picture(os.path.join(FIGURE_DIR, "kmeans_cluster_radar_profiles.png"), PInches(0.7), PInches(1.35), PInches(5.6))
    if os.path.exists(os.path.join(FIGURE_DIR, "kmeans_feature_importance.png")):
        s13.shapes.add_picture(os.path.join(FIGURE_DIR, "kmeans_feature_importance.png"), PInches(6.6), PInches(1.5), PInches(6.1))

    # SLIDE 14: WHY K-MEANS OVER RFM
    s14 = prs.slides.add_slide(blank_layout)
    add_header(s14, "Methodology Selection: Why K-Means Was Chosen Over RFM", "Strategic Rationale")
    if os.path.exists(os.path.join(FIGURE_DIR, "kmeans_vs_rfm_comparison.png")):
        s14.shapes.add_picture(os.path.join(FIGURE_DIR, "kmeans_vs_rfm_comparison.png"), PInches(0.5), PInches(1.4), PInches(6.7))
    add_bullet_list(
        s14, 7.4, 1.5, 5.4, 5.2,
        [
            ("1. Captures Clinical Acuity:", "RFM sees only R, F, M; K-Means adds LOS, admission rate, labs & specialty diversity."),
            ("2. Resolves Zero-Spend Schemes:", "K-Means isolates Subsidized Inpatients (50.3% of bed-days) from walk-in OPD visits despite ₹0 retail spend."),
            ("3. Balanced Cluster Sizes:", "Every K-Means cluster sits in 16.3%–23.1% (>=5% rule with huge margin)."),
            ("4. Dual Operational Layer:", "Use K-Means for bed & department capacity planning; pair with RFM rules for frontline CRM recall."),
        ],
        title_size=13, body_size=12, space_after=12,
    )

    # SLIDE 15: LONGITUDINAL STABILITY (STRETCH)
    s15 = prs.slides.add_slide(blank_layout)
    add_header(s15, "Longitudinal Segment Stability & Migration Matrix (Stretch Goal)", "Stability Analysis")
    if os.path.exists(os.path.join(FIGURE_DIR, "segment_migration_heatmap.png")):
        s15.shapes.add_picture(os.path.join(FIGURE_DIR, "segment_migration_heatmap.png"), PInches(0.6), PInches(1.35), PInches(7.3))
    add_bullet_list(
        s15, 8.1, 1.6, 4.7, 5.0,
        [
            ("• Cohort Tracked:", "53,434 common patients observed in both 11-month periods."),
            ("• Retention / Migration:", "34.75% stayed in same cohort; 65.25% migrated; ARI = 0.0449."),
            ("• Chronic Stickiness:", "Loyal Regular Patients achieved highest retention at 46.3%."),
            ("• Recovery Drift:", "25.1% of High-Value Active shifted to At-Risk post-recovery; 39.3% stabilized in Loyal Regular."),
        ],
        title_size=13, body_size=12, space_after=12,
    )

    # SLIDE 16: K-MEANS PER-CLUSTER ACTIONS
    s16 = prs.slides.add_slide(blank_layout)
    add_header(s16, "Concrete Actions, Cost, Benefit & Targets per K-Means Cluster", "Action Plan")
    km_rec_path = os.path.join("data", "processed", "kmeans_business_recommendations.csv")
    if os.path.exists(km_rec_path):
        krdf = pd.read_csv(km_rec_path)
        items16 = [
            (
                f"✔ C{int(r['cluster_id'])} ({r['cluster_name']}):",
                f"{r['recommended_action'].split(':')[0]} | Cost: ₹{r['estimated_cost_inr']/1e5:.1f}L -> Benefit: ₹{r['expected_benefit_inr']/1e5:.1f}L ({r['roi_pct']:.0f}% ROI) | Target: {r['target_value']}",
            )
            for _, r in krdf.iterrows()
        ]
        add_bullet_list(s16, 0.7, 1.35, 11.9, 5.7, items16, title_size=13, body_size=12.5, space_after=11)

    # SLIDE 17: EXECUTIVE SENSITIVITY MODELING
    s17 = prs.slides.add_slide(blank_layout)
    add_header(s17, "Financial Sensitivity Modeling: Bear, Base & Bull Scenarios", "Capital ROI")
    if os.path.exists(os.path.join(FIGURE_DIR, "scenario_financial_analysis.png")):
        s17.shapes.add_picture(os.path.join(FIGURE_DIR, "scenario_financial_analysis.png"), PInches(0.6), PInches(1.4), PInches(6.3))
    box17 = s17.shapes.add_shape(pptx.enum.shapes.MSO_SHAPE.ROUNDED_RECTANGLE, PInches(7.2), PInches(1.4), PInches(5.5), PInches(5.3))
    box17.fill.solid()
    box17.fill.fore_color.rgb = PRGBColor(235, 248, 255)
    box17.line.color.rgb = PRGBColor(190, 227, 248)
    add_bullet_list(
        s17, 7.4, 1.65, 5.1, 4.8,
        [
            ("• Bear Case (60% Adoption):", "Cost ₹49.2L -> Benefit ₹102.6L | Net +₹53.4L | 108.5% ROI | 5,040 bed-days freed."),
            ("• Base Case (100% Target):", "Cost ₹61.5L -> Benefit ₹171.0L | Net +₹109.5L | 178.0% ROI | 8,400 bed-days freed."),
            ("• Bull Case (130% Adoption):", "Cost ₹67.7L -> Benefit ₹222.3L | Net +₹154.7L | 228.6% ROI | 10,920 bed-days freed."),
            ("• Downside Protection:", "Positive net value > ₹53L guaranteed even at 60% recall responsiveness."),
        ],
        title_size=13, body_size=12.5, space_after=12,
    )

    # SLIDE 18: DELIVERABLES & CONCLUSION
    s18 = prs.slides.add_slide(blank_layout)
    add_header(s18, "Deliverables Summary, Production QA & Next Steps", "Conclusion")
    add_bullet_list(
        s18, 0.8, 1.4, 11.7, 5.5,
        [
            ("★ Executable Notebooks:", "3 fully rendered Jupyter notebooks (notebooks/01, 02, 03) with inline tables & charts."),
            ("★ Segment Profiles & Migration Chart:", "segment_profiles.csv + segment_migration_chart.png tracking 53,434 patients."),
            ("★ Academic & Executive Reports:", "HospitalIQ_Final_Report.docx & 18-slide HospitalIQ_Business_Presentation.pptx."),
            ("★ Automated Testing (100%):", "37/37 Pytest checks verified across GST tax rules, leak-free features & ANOVA p < 0.0001."),
            ("★ Live Interactive Web BI:", "Deployed on Streamlit Community Cloud: https://hospiq-n.streamlit.app/"),
        ],
        title_size=15, body_size=14, space_after=13,
    )

    prs.save(PPTX_PATH)
    shutil.copy(PPTX_PATH, os.path.basename(PPTX_PATH))
    if os.path.exists("submission"):
        shutil.copy(PPTX_PATH, os.path.join("submission", os.path.basename(PPTX_PATH)))
    print(f"HospitalIQ Business Presentation saved successfully: {PPTX_PATH}, root, and submission/")
    return PPTX_PATH


if __name__ == "__main__":
    generate_word_report()
    generate_business_presentation()
