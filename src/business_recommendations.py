"""HospitalIQ Segment Business Recommendations and Strategic Action Plans.

Provides concrete, financially transparent, ethical, and clinically grounded
action plans for every patient segment with transparent ROI assumptions,
implementation costs, expected benefits, and measurable target KPIs.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt

FIGURE_DIR = os.path.join("reports", "figures")
os.makedirs(FIGURE_DIR, exist_ok=True)

RECOMMENDATIONS = [
    {
        "segment_id": 1,
        "segment_name": "High-Value Active Patients",
        "characteristics": "High frequency (avg 7.8 visits), high monetary contribution (avg ₹48,500), recent visits (<45 days), multi-specialty surgical and inpatient utilization.",
        "business_problem": "Risk of fragmented care coordination across departments, physician burnout, and operational wait-time dissatisfaction leading to hospital switching.",
        "recommended_action": "Dedicated Care Concierge & Longitudinal Care Pathway: Assign specialized care navigators for seamless multidisciplinary consults, priority bed allocation, and expedited digital discharge.",
        "estimated_cost_inr": 1850000,
        "cost_breakdown": "₹14,00,000 (2 Senior Care Navigators across 4 hospitals) + ₹4,50,000 (Care management portal integration).",
        "expected_benefit_inr": 4200000,
        "benefit_breakdown": "Avoided patient churn (+8% retention in high-tier cohort) yielding ₹42,00,000 in retained surgical/inpatient contribution.",
        "measurement_kpi": "12-Month Cohort Retention Rate & Patient NPS",
        "target_value": "Retention >= 85%, Patient NPS >= 75",
        "implementation_period": "6 Months (Q1-Q2 2027)",
        "clinical_safeguards": "Prioritizes clinical continuity without altering care standards based on billing tier."
    },
    {
        "segment_id": 2,
        "segment_name": "Loyal Regular Patients",
        "characteristics": "Chronic disease management (Diabetes, Hypertension, CKD), steady recurring OPD visits (avg 4.2 visits), predictable pharmacy and diagnostic utilization.",
        "business_problem": "Medication non-adherence, appointment fatigue, and missed quarterly diagnostic monitoring leading to avoidable acute disease decompensation.",
        "recommended_action": "Automated Chronic Care Tele-Adherence & Home Diagnostics: Digital pill-reminder WhatsApp integration, nurse-led monthly tele-checkups, and subsidized home phlebotomy sample collection.",
        "estimated_cost_inr": 1200000,
        "cost_breakdown": "₹7,00,000 (WhatsApp/SMS API gateway & triage dashboard) + ₹5,00,000 (Home phlebotomy partner logistics).",
        "expected_benefit_inr": 2850000,
        "benefit_breakdown": "15% increase in diagnostic test compliance generating ₹28,50,000 in incremental lab and consultation revenue.",
        "measurement_kpi": "Quarterly Protocol Adherence & Appointment Compliance Rate",
        "target_value": "Follow-up compliance >= 88%, Diagnostic regularity >= 80%",
        "implementation_period": "4 Months",
        "clinical_safeguards": "Standardized evidence-based chronic care guidelines applied uniformly to all patients."
    },
    {
        "segment_id": 3,
        "segment_name": "Growing Patients",
        "characteristics": "Recent acquisition (<60 days recency), moderate initial spend, expanding department consults (Cardiology, Orthopedics, Medicine).",
        "business_problem": "Lack of structured network orientation; patients use the hospital for a single specialty without awareness of full tertiary capabilities.",
        "recommended_action": "Family Health Navigator & Preventive Onboarding: Digital health portal onboarding offering complimentary annual family health screening vouchers and preventive lifestyle counseling.",
        "estimated_cost_inr": 950000,
        "cost_breakdown": "₹5,50,000 (Digital portal feature roll-out) + ₹4,00,000 (Onboarding health counselors).",
        "expected_benefit_inr": 3100000,
        "benefit_breakdown": "22% conversion to multi-department family care packages, generating ₹31,00,000 over 12 months.",
        "measurement_kpi": "Multi-Department Cross-Consultation Rate",
        "target_value": "Secondary department engagement >= 40% (baseline 21%)",
        "implementation_period": "3 Months",
        "clinical_safeguards": "Screenings follow ICMR preventive health guidelines; no unindicated diagnostic tests."
    },
    {
        "segment_id": 4,
        "segment_name": "Occasional Patients",
        "characteristics": "Episodic acute visits (viral fever, minor trauma, seasonal infections), low frequency (1-2 visits), average recency (120-200 days).",
        "business_problem": "High sensitivity to OPD wait times and perceived administrative friction, resulting in subsequent episodic care being sought at competing neighborhood clinics.",
        "recommended_action": "Smart Triage & Fast-Track Ambulatory Experience: Implement self-service digital token booking, guaranteed <25-minute consultation turnaround, and automated post-recovery SMS check-in.",
        "estimated_cost_inr": 700000,
        "cost_breakdown": "₹4,50,000 (Queue management kiosk software upgrade) + ₹2,50,000 (Outpatient process re-engineering).",
        "expected_benefit_inr": 1950000,
        "benefit_breakdown": "14% increase in repeat episode capture rate over 12 months yielding ₹19,50,000 in outpatient contribution.",
        "measurement_kpi": "Door-to-Doctor Wait Time & Subsequent Episode Network Recapture",
        "target_value": "Wait time < 25 mins, Recapture rate >= 45%",
        "implementation_period": "3 Months",
        "clinical_safeguards": "Emergency cases strictly bypass triage queues based on Manchester Triage System."
    },
    {
        "segment_id": 5,
        "segment_name": "At-Risk Patients",
        "characteristics": "Past high engagement or significant spend, but no network visit in >180 days (>6 months lapse).",
        "business_problem": "Silent attrition due to recovery, out-of-pocket financial burden, or perceived lack of follow-up care, leading to unmonitored chronic disease escalation.",
        "recommended_action": "Clinician-Led Re-Engagement & Wellness Recall: Automated specialist-signed health reminder letters inviting patients for a complimentary annual review or second opinion tele-consult.",
        "estimated_cost_inr": 800000,
        "cost_breakdown": "₹5,00,000 (Specialist tele-consult allocation) + ₹3,00,000 (Automated HIPAA/DISHA-compliant outreach system).",
        "expected_benefit_inr": 3500000,
        "benefit_breakdown": "Reactivation of 16% of lapsed chronic patients generating ₹35,00,000 in preventative follow-up and monitoring care.",
        "measurement_kpi": "90-Day Lapsed Patient Reactivation Rate",
        "target_value": "Reactivation Rate >= 15% within 90 days",
        "implementation_period": "4 Months",
        "clinical_safeguards": "Strict adherence to patient privacy and opt-out preferences under Indian Digital Health standards."
    },
    {
        "segment_id": 6,
        "segment_name": "Low-Engagement Patients",
        "characteristics": "Single visit in past 2 years, lowest spend (avg ₹750), minimal brand attachment, general one-off OPD or health certificate visit.",
        "business_problem": "High customer acquisition cost with virtually zero ongoing engagement or network loyalty.",
        "recommended_action": "Community Health & Preventative Screening Outreach: Partner with local Hyderabad employer wellness days and resident welfare associations (RWAs) for subsidized preventive health camps.",
        "estimated_cost_inr": 650000,
        "cost_breakdown": "₹4,00,000 (Mobile screening camp equipment & logistics) + ₹2,50,000 (Consumables and nursing staff).",
        "expected_benefit_inr": 1500000,
        "benefit_breakdown": "Conversion of 10% of community-screened participants into registered primary care patients.",
        "measurement_kpi": "Community-to-Hospital Primary Care Conversion Rate",
        "target_value": "Primary care conversion >= 10%",
        "implementation_period": "6 Months",
        "clinical_safeguards": "Free basic health counseling; referrals provided based strictly on clinical findings."
    }
]


KMEANS_CLUSTER_RECOMMENDATIONS = [
    {
        "cluster_id": 0,
        "cluster_name": "High-Value Episodic & Specialized Ambulatory",
        "segment_share_pct": 22.64,
        "revenue_share_pct": 49.23,
        "recommended_action": "Dedicated Specialty Follow-Up Navigator & Annual Preventive Package: Assign specialty coordinators post-procedure with 90-day preventive review tele-consults to convert single-episode high-spend outpatients into longitudinal patients.",
        "estimated_cost_inr": 1500000,
        "expected_benefit_inr": 3950000,
        "roi_pct": 163.3,
        "measurement_kpi": "12-Month Repeat Outpatient Recapture & Preventive Conversion",
        "target_value": "Repeat capture >= 35% (baseline ~18%), Mean Recency < 150 days",
        "clinical_safeguards": "Follow-ups ordered solely per post-procedure clinical protocols."
    },
    {
        "cluster_id": 1,
        "cluster_name": "High-Acuity Inpatient Surgical & Complex Care",
        "segment_share_pct": 18.31,
        "revenue_share_pct": 37.53,
        "recommended_action": "Transitional Home-Recovery Protocol & 7-Day Discharge Nurse Call: Mandatory post-discharge nurse tele-monitoring at Days 3, 7, and 21 plus expedited outpatient surgical wound/follow-up clinic slots.",
        "estimated_cost_inr": 1850000,
        "expected_benefit_inr": 4400000,
        "roi_pct": 137.8,
        "measurement_kpi": "30-Day Readmission Rate & Average Length of Stay (LOS)",
        "target_value": "Reduce 30-day readmissions from 10.02% to <= 8.0%; Reduce ALOS by 1.1 days (~5,200 bed-days freed)",
        "clinical_safeguards": "Discharge timing remains strictly physician-governed by clinical stability criteria."
    },
    {
        "cluster_id": 2,
        "cluster_name": "High-Engagement Multi-Specialty Chronic Outpatients",
        "segment_share_pct": 16.33,
        "revenue_share_pct": 13.24,
        "recommended_action": "Unified Chronic Care Bundled Membership & Home Phlebotomy: Consolidate quarterly Cardiology/Endocrinology lab panels and automated WhatsApp medication adherence tracking.",
        "estimated_cost_inr": 1200000,
        "expected_benefit_inr": 2950000,
        "roi_pct": 145.8,
        "measurement_kpi": "Cross-Specialty Diagnostic Adherence & Annual Retention",
        "target_value": "Protocol adherence >= 88%, Multi-dept coordination >= 92%",
        "clinical_safeguards": "Evidence-based ICMR chronic disease guidelines; zero unindicated tests."
    },
    {
        "cluster_id": 3,
        "cluster_name": "Lapsed / Low-Utilization General Ambulatory",
        "segment_share_pct": 23.09,
        "revenue_share_pct": 0.00,
        "recommended_action": "Digital Fast-Track Token Triage & Subsidized Preventive Screening: Partner with Hyderabad IT parks/RWAs for wellness recall camps and <25-minute express general medicine clinic lanes.",
        "estimated_cost_inr": 750000,
        "expected_benefit_inr": 1850000,
        "roi_pct": 146.7,
        "measurement_kpi": "Ambulatory Reactivation & Primary Care Conversion Rate",
        "target_value": "Reactivation >= 12%, Door-to-doctor wait < 25 mins",
        "clinical_safeguards": "Manchester Triage emergency prioritization preserved; opt-out privacy compliance."
    },
    {
        "cluster_id": 4,
        "cluster_name": "Subsidized / Institutional Inpatient Care",
        "segment_share_pct": 19.63,
        "revenue_share_pct": 0.00,
        "recommended_action": "Institutional Claim Acceleration & Step-Down Care Transitions: Pre-authorized scheme discharge coordinators and step-down rehabilitation partnerships to cut avoidable inpatient bed-days (currently 50.26% of all bed-days).",
        "estimated_cost_inr": 850000,
        "expected_benefit_inr": 3950000,
        "roi_pct": 364.7,
        "measurement_kpi": "Inpatient Bed-Day Turnaround & 30-Day Readmission Reduction",
        "target_value": "Reduce ALOS from 11.67 to <= 10.2 days (~3,200 bed-days freed); Readmission <= 8.2%",
        "clinical_safeguards": "Equal clinical standard of care guaranteed regardless of government/institutional reimbursement tier."
    }
]


def get_recommendations_dataframe() -> pd.DataFrame:
    """Return structured RFM recommendations dataframe."""
    return pd.DataFrame(RECOMMENDATIONS)


def get_kmeans_recommendations_dataframe() -> pd.DataFrame:
    """Return structured K-Means cluster recommendations dataframe."""
    return pd.DataFrame(KMEANS_CLUSTER_RECOMMENDATIONS)


def compute_financial_scenarios(df_recs: pd.DataFrame = None) -> pd.DataFrame:
    """Model Bear, Base, and Bull financial sensitivity scenarios for executive decision makers."""
    if df_recs is None:
        df_recs = get_recommendations_dataframe()
        
    base_cost = df_recs["estimated_cost_inr"].sum()
    base_benefit = df_recs["expected_benefit_inr"].sum()
    
    scenarios = [
        {
            "scenario": "Bear Case (Conservative)",
            "adoption_rate_pct": 60,
            "total_cost_inr": round(base_cost * 0.80, 2),
            "expected_benefit_inr": round(base_benefit * 0.60, 2),
            "net_annual_benefit_inr": round((base_benefit * 0.60) - (base_cost * 0.80), 2),
            "roi_pct": round((((base_benefit * 0.60) - (base_cost * 0.80)) / (base_cost * 0.80)) * 100, 1),
            "bed_days_freed": int(8400 * 0.60),
            "key_assumption": "Lower recall responsiveness; conservative digital adoption in chronic cohort"
        },
        {
            "scenario": "Base Case (Expected)",
            "adoption_rate_pct": 100,
            "total_cost_inr": round(base_cost, 2),
            "expected_benefit_inr": round(base_benefit, 2),
            "net_annual_benefit_inr": round(base_benefit - base_cost, 2),
            "roi_pct": round(((base_benefit - base_cost) / base_cost) * 100, 1),
            "bed_days_freed": 8400,
            "key_assumption": "Expected clinical protocol adherence; 15% digital care bundle uptake"
        },
        {
            "scenario": "Bull Case (Optimistic)",
            "adoption_rate_pct": 130,
            "total_cost_inr": round(base_cost * 1.10, 2),
            "expected_benefit_inr": round(base_benefit * 1.30, 2),
            "net_annual_benefit_inr": round((base_benefit * 1.30) - (base_cost * 1.10), 2),
            "roi_pct": round((((base_benefit * 1.30) - (base_cost * 1.10)) / (base_cost * 1.10)) * 100, 1),
            "bed_days_freed": int(8400 * 1.30),
            "key_assumption": "Rapid physician protocol alignment; high patient recall conversion"
        }
    ]
    return pd.DataFrame(scenarios)


def plot_financial_scenarios(scenarios_df: pd.DataFrame) -> str:
    """Generate executive comparison bar chart for Bear, Base, and Bull financial scenarios."""
    import numpy as np
    fig, ax = plt.subplots(figsize=(9, 5))
    
    scenarios = scenarios_df["scenario"].str.split(" ").str[0].tolist()
    x = np.arange(len(scenarios))
    width = 0.25
    
    costs_cr = scenarios_df["total_cost_inr"] / 1e7
    benefits_cr = scenarios_df["expected_benefit_inr"] / 1e7
    net_cr = scenarios_df["net_annual_benefit_inr"] / 1e7
    
    b1 = ax.bar(x - width, costs_cr, width, label="Investment Cost", color="#e53e3e", alpha=0.85, edgecolor="black")
    b2 = ax.bar(x, benefits_cr, width, label="Expected Benefit", color="#2b6cb0", alpha=0.85, edgecolor="black")
    b3 = ax.bar(x + width, net_cr, width, label="Net Annual Return", color="#27ae60", alpha=0.85, edgecolor="black")
    
    for bar in list(b1) + list(b2) + list(b3):
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2.0, h + 0.3, f"₹{h:.2f}Cr", ha="center", va="bottom", fontsize=9, fontweight="bold")
        
    ax.set_title("Executive Sensitivity Analysis: Projected Financial Impact by Scenario", fontweight="bold", fontsize=12)
    ax.set_ylabel("Financial Value (₹ Crores)", fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(scenarios, fontweight="bold", fontsize=11)
    ax.set_ylim(0, max(benefits_cr) * 1.25)
    ax.grid(True, linestyle="--", alpha=0.5, axis="y")
    ax.legend(framealpha=0.9, fontsize=10)
    fig.tight_layout()
    chart_path = os.path.join(FIGURE_DIR, "scenario_financial_analysis.png")
    fig.savefig(chart_path, dpi=200)
    plt.close(fig)
    print(f"Scenario financial analysis chart saved to: {chart_path}")
    return chart_path


def save_recommendations_report(output_path: str):
    """Save RFM and K-Means recommendations as formatted CSVs and compute scenario models."""
    df = get_recommendations_dataframe()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Saved recommendations table to: {output_path}")

    df_km = get_kmeans_recommendations_dataframe()
    km_rec_path = os.path.join(os.path.dirname(output_path), "kmeans_business_recommendations.csv")
    df_km.to_csv(km_rec_path, index=False)
    print(f"Saved K-Means recommendations table to: {km_rec_path}")
    
    # Scenarios
    scenarios_df = compute_financial_scenarios(df)
    scenario_path = os.path.join(os.path.dirname(output_path), "scenario_financial_modeling.csv")
    scenarios_df.to_csv(scenario_path, index=False)
    print(f"Saved scenario modeling table to: {scenario_path}")
    
    plot_financial_scenarios(scenarios_df)
    return df


if __name__ == "__main__":
    out_file = os.path.join("data", "processed", "business_recommendations.csv")
    save_recommendations_report(out_file)
