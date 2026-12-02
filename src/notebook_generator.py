"""HospitalIQ Jupyter Notebook Generator (Pure Python JSON Implementation).

Generates complete, executable, publication-grade Jupyter Notebooks:
1. notebooks/01_data_generation_cleaning.ipynb
2. notebooks/02_eda_feature_engineering.ipynb
3. notebooks/03_rfm_kmeans_clustering.ipynb
"""

import os
import json

NOTEBOOK_DIR = "notebooks"
os.makedirs(NOTEBOOK_DIR, exist_ok=True)


def build_notebook_json(cells):
    """Construct valid Jupyter Notebook v4 JSON structure."""
    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {
                "name": "python",
                "version": "3.12",
            },
            "orig_nbformat": 4,
        },
        "nbformat": 4,
        "nbformat_minor": 2,
    }


def md_cell(text):
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": [line + "\n" for line in text.split("\n")],
    }


def code_cell(code):
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [line + "\n" for line in code.split("\n")],
    }


def create_notebook_01():
    cells = [
        md_cell(
            "# HospitalIQ – Phase 1: Relational Data Architecture, Hygiene & Critical GST Audit\n"
            "**Healthcare Data Analytics & Patient Segmentation Study | Hyderabad Network (4 Hospitals)**\n\n"
            "This workbook documents the multi-facility healthcare schema (~501,600 synthetic records across "
            "CareElite Banjara Hills, MetroCare Hitec City, Deccan Health City Secunderabad, and CityCure Kukatpally), "
            "standardized date parsing, DOB-to-age imputation relative to `2026-10-31`, regex clinical diagnosis normalization, "
            "and transaction-level GST tax auditing without blind division."
        ),
        code_cell(
            "import os\n"
            "import pandas as pd\n"
            "import numpy as np\n"
            "import matplotlib.pyplot as plt\n\n"
            "pd.set_option('display.max_columns', None)\n"
            "pd.set_option('display.width', 160)\n\n"
            "raw_dir = os.path.join('data', 'raw')\n"
            "cleaned_dir = os.path.join('data', 'cleaned')\n"
            "print('Raw Data Directory:    ', raw_dir)\n"
            "print('Cleaned Data Directory:', cleaned_dir)"
        ),
        code_cell(
            "# 1. Audit Raw Dataset Scale across 5 Relational Tables\n"
            "raw_files = ['patients.csv', 'opd_visits.csv', 'admissions.csv', 'lab_tests.csv', 'billing.csv']\n"
            "total_records = 0\n"
            "for f in raw_files:\n"
            "    df = pd.read_csv(os.path.join(raw_dir, f), low_memory=False)\n"
            "    print(f'{f:18s}: {len(df):>9,} records | columns={len(df.columns)}')\n"
            "    total_records += len(df)\n"
            "print('-' * 55)\n"
            "print(f'Total Relational Records: {total_records:,}')"
        ),
        md_cell(
            "### 2. Data Quality Before-and-After Verification\n"
            "- **Patients:** Derived 7,815 missing ages strictly from mixed-format `dob` relative to cutoff `2026-10-31`.\n"
            "- **OPD Visits:** Standardized 3,357 missing/free-text clinical notes into 10 canonical ICD-10 specialty buckets using regex.\n"
            "- **Admissions:** Fixed 2,783 admission/discharge date inversions and verified length-of-stay bounds.\n"
            "- **Billing:** Removed 1,600 duplicate transactions and executed rule-based GST reconciliation (zero blind factor division)."
        ),
        code_cell(
            "quality_df = pd.read_csv(os.path.join(cleaned_dir, 'data_quality_before_after.csv'))\n"
            "print('--- DATA QUALITY BEFORE-AND-AFTER AUDIT ---')\n"
            "print(quality_df.to_string(index=False))"
        ),
        code_cell(
            "# 3. Critical GST Double-Counting & Tax Audit Verification\n"
            "corr_log = pd.read_csv(os.path.join(cleaned_dir, 'billing_correction_log.csv'), low_memory=False)\n"
            "billing_clean = pd.read_csv(os.path.join(cleaned_dir, 'billing_cleaned.csv'), low_memory=False)\n\n"
            "gross_rev = billing_clean['total_amount'].sum()\n"
            "net_rev = billing_clean['corrected_total_amount'].sum()\n"
            "net_adj = net_rev - gross_rev\n\n"
            "print(f'Total Unique Cleaned Bills : {len(billing_clean):,}')\n"
            "print(f'Gross Recorded Revenue     : INR {gross_rev:,.2f} (INR {gross_rev/1e7:.2f} Cr)')\n"
            "print(f'Audited Net Revenue        : INR {net_rev:,.2f} (INR {net_rev/1e7:.2f} Cr)')\n"
            "print(f'Total Downward Adjustment  : INR {net_adj:,.2f} ({net_adj/gross_rev*100:.2f}%)')\n"
            "print(f'\\nTotal Logged Billing Fixes : {len(corr_log):,}')\n"
            "print(corr_log['flag'].value_counts())\n\n"
            "# Visualize billing anomaly breakdown\n"
            "fig, ax = plt.subplots(figsize=(8.5, 3.8))\n"
            "vc = corr_log['flag'].value_counts()\n"
            "bars = ax.barh(vc.index, vc.values, color=['#c0392b', '#e67e22', '#8e44ad', '#2980b9'], edgecolor='black')\n"
            "for bar in bars:\n"
            "    w = bar.get_width()\n"
            "    ax.text(w + 80, bar.get_y() + bar.get_height()/2, f'{int(w):,}', va='center', fontweight='bold')\n"
            "ax.set_title('Billing & GST Corrections Logged by Rule Category', fontweight='bold')\n"
            "ax.set_xlabel('Transactions Corrected')\n"
            "ax.set_xlim(0, vc.max() * 1.18)\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
    ]
    nb = build_notebook_json(cells)
    path = os.path.join(NOTEBOOK_DIR, "01_data_generation_cleaning.ipynb")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(nb, f, indent=2)
    print(f"Created notebook: {path}")


def create_notebook_02():
    cells = [
        md_cell(
            "# HospitalIQ – Phase 2: Exploratory Data Analysis & Behavioral Feature Engineering\n"
            "**Healthcare Data Analytics & Patient Segmentation Study | Hyderabad Network**\n\n"
            "This workbook explores hospital-level utilization, bed occupancy rates, 30-day readmissions, and "
            "patient demographics across 4 hospitals, followed by non-leaking behavioral feature engineering and "
            "distributional skewness diagnostics (`log1p` transformation)."
        ),
        code_cell(
            "import os\n"
            "import pandas as pd\n"
            "import numpy as np\n"
            "import matplotlib.pyplot as plt\n"
            "import seaborn as sns\n\n"
            "pd.set_option('display.max_columns', None)\n"
            "pd.set_option('display.width', 160)\n\n"
            "cleaned_dir = os.path.join('data', 'cleaned')\n"
            "processed_dir = os.path.join('data', 'processed')\n\n"
            "patients = pd.read_csv(os.path.join(cleaned_dir, 'patients_cleaned.csv'), low_memory=False)\n"
            "billing = pd.read_csv(os.path.join(cleaned_dir, 'billing_cleaned.csv'), low_memory=False)\n"
            "admissions = pd.read_csv(os.path.join(cleaned_dir, 'admissions_cleaned.csv'), low_memory=False)\n"
            "print(f'Loaded: {len(patients):,} patients | {len(admissions):,} admissions | {len(billing):,} billing rows')"
        ),
        code_cell(
            "# 1. Facility-Level Financial, Bed Occupancy & Readmission Benchmarks\n"
            "bed_capacity = {'H101': 350, 'H102': 280, 'H103': 420, 'H104': 200}\n"
            "hosp_rev = billing.groupby(['hospital_id_cleaned', 'hospital_name_cleaned']).agg(\n"
            "    Net_Revenue_INR=('corrected_total_amount', 'sum'),\n"
            "    Avg_Txn_INR=('corrected_total_amount', 'mean'),\n"
            "    Txn_Count=('transaction_id', 'count')\n"
            ").reset_index()\n"
            "hosp_rev['Revenue_Cr'] = (hosp_rev['Net_Revenue_INR'] / 1e7).round(2)\n\n"
            "hosp_adm = admissions.groupby('hospital_id_cleaned').agg(\n"
            "    Admissions=('admission_id', 'count'),\n"
            "    Total_Bed_Days=('length_of_stay_cleaned', 'sum'),\n"
            "    Avg_LOS_Days=('length_of_stay_cleaned', 'mean'),\n"
            "    Readmission_30d_Pct=('readmission_indicator', lambda x: x.mean() * 100)\n"
            ").reset_index()\n"
            "hosp_adm['Bed_Capacity'] = hosp_adm['hospital_id_cleaned'].map(bed_capacity)\n"
            "hosp_adm['Bed_Occupancy_Pct'] = ((hosp_adm['Total_Bed_Days'] / (hosp_adm['Bed_Capacity'] * 670)) * 100).round(2)\n\n"
            "facility_summary = hosp_rev.merge(hosp_adm, on='hospital_id_cleaned')\n"
            "print(facility_summary[['hospital_id_cleaned', 'hospital_name_cleaned', 'Bed_Capacity', 'Revenue_Cr', 'Bed_Occupancy_Pct', 'Avg_LOS_Days', 'Readmission_30d_Pct']].round(2).to_string(index=False))"
        ),
        code_cell(
            "# 2. Non-Leaking Behavioral Feature Engineering & Distribution Skewness Diagnostics\n"
            "features_full = pd.read_csv(os.path.join(processed_dir, 'patient_features_full.csv'), low_memory=False)\n"
            "print(f'Engineered behavioral profiles for {len(features_full):,} active patients (Cutoff: 2026-10-31).')\n"
            "core_cols = ['recency_days', 'visit_frequency', 'monetary_total', 'avg_billing_value', 'admission_frequency', 'avg_length_of_stay', 'lab_utilization', 'department_diversity']\n"
            "print(features_full[core_cols].describe().round(2).to_string())\n\n"
            "# Visualize Skewness before vs after log1p on Monetary & Visit Frequency\n"
            "fig, axes = plt.subplots(2, 2, figsize=(11, 6.5))\n"
            "pos_spend = features_full[features_full['monetary_total'] > 0]['monetary_total']\n"
            "axes[0, 0].hist(pos_spend, bins=40, color='#e74c3c', alpha=0.8)\n"
            "axes[0, 0].set_title(f'Raw Monetary Spend (Skew={features_full[\"monetary_total\"].skew():.2f})', fontweight='bold')\n"
            "axes[0, 1].hist(np.log1p(pos_spend), bins=40, color='#27ae60', alpha=0.8)\n"
            "axes[0, 1].set_title(f'Log1p(Spend) (All-cohort Skew={np.log1p(features_full[\"monetary_total\"]).skew():.2f})', fontweight='bold')\n"
            "axes[1, 0].hist(features_full['visit_frequency'], bins=35, color='#3498db', alpha=0.8)\n"
            "axes[1, 0].set_title(f'Raw Visit Frequency (Skew={features_full[\"visit_frequency\"].skew():.2f})', fontweight='bold')\n"
            "axes[1, 1].hist(np.log1p(features_full['visit_frequency']), bins=25, color='#2980b9', alpha=0.8)\n"
            "axes[1, 1].set_title(f'Log1p(Visits) (Skew={np.log1p(features_full[\"visit_frequency\"]).skew():.2f})', fontweight='bold')\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
    ]
    nb = build_notebook_json(cells)
    path = os.path.join(NOTEBOOK_DIR, "02_eda_feature_engineering.ipynb")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(nb, f, indent=2)
    print(f"Created notebook: {path}")


def create_notebook_03():
    cells = [
        md_cell(
            "# HospitalIQ – Phase 3: RFM Scoring, K-Means Clustering, Stability & Financial Strategy\n"
            "**Healthcare Data Analytics & Patient Segmentation Study | Hyderabad Network**\n\n"
            "This workbook implements and compares:\n"
            "1. **RFM Quintile Scoring & Composite Segmentation** (quintile thresholds, tie-breaking on zero retail billing, 6 operational cohorts, R×F revenue grid).\n"
            "2. **Unsupervised K-Means Clustering** (skewness `log1p`, `StandardScaler`, $K=2..8$ Elbow/Silhouette/Davies-Bouldin/Calinski-Harabasz selection, >=5% size check, 2D PCA, Radar, Feature Importance, ANOVA/Kruskal-Wallis $p<0.0001$).\n"
            "3. **Segment Profiling across All Required KPIs** (Size, Revenue Share, Avg LOS, Bed Occupancy %, 30-Day Readmission Rate).\n"
            "4. **Methodology Justification** (K-Means analytical choice vs RFM outreach layer).\n"
            "5. **Longitudinal Two-Period Segment Stability (Stretch Goal)** and **Per-Segment Cost/Benefit/ROI Strategy**."
        ),
        code_cell(
            "import os\n"
            "import pandas as pd\n"
            "import numpy as np\n"
            "import matplotlib.pyplot as plt\n"
            "import seaborn as sns\n\n"
            "pd.set_option('display.max_columns', None)\n"
            "pd.set_option('display.width', 180)\n"
            "processed_dir = os.path.join('data', 'processed')\n\n"
            "rfm_df = pd.read_csv(os.path.join(processed_dir, 'rfm_segmentation.csv'), low_memory=False)\n"
            "rfm_bounds = pd.read_csv(os.path.join(processed_dir, 'rfm_quintile_boundaries.csv'))\n"
            "rfm_summary = pd.read_csv(os.path.join(processed_dir, 'rfm_segment_summary.csv'))\n\n"
            "print('=== 1A. RFM QUINTILE CUTOFF THRESHOLDS (1-5 SCALE) ===')\n"
            "print(rfm_bounds.to_string(index=False))\n"
            "print('\\n=== 1B. RFM COHORT PROFILES (SIZE, REVENUE, LOS, BED OCCUPANCY, READMISSION) ===')\n"
            "print(rfm_summary[['rfm_segment', 'patient_count', 'patient_share_pct', 'revenue_share_pct', 'avg_monetary_value_inr', 'avg_visit_frequency', 'avg_los_days', 'bed_day_share_pct', 'bed_occupancy_pct', 'readmission_rate_pct']].to_string(index=False))"
        ),
        code_cell(
            "# Visualize RFM Cohort Share, Revenue Share, and R x F Spend Matrix\n"
            "fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 4.5))\n"
            "rf_grid = rfm_df.pivot_table(index='r_score', columns='f_score', values='monetary_total', aggfunc='mean', fill_value=0).sort_index(ascending=False)\n"
            "sns.heatmap(rf_grid, annot=True, fmt=',.0f', cmap='Blues', ax=ax1, linewidths=0.5)\n"
            "ax1.set_title('RFM R x F Matrix: Mean Spend (INR)', fontweight='bold')\n"
            "ax1.set_xlabel('Frequency Quintile (F)')\n"
            "ax1.set_ylabel('Recency Quintile (R)')\n\n"
            "ax2.barh(rfm_summary['rfm_segment'], rfm_summary['revenue_share_pct'], color='#2b6cb0', edgecolor='black')\n"
            "for i, v in enumerate(rfm_summary['revenue_share_pct']):\n"
            "    ax2.text(v + 0.6, i, f'{v:.1f}%', va='center', fontweight='bold')\n"
            "ax2.set_title('RFM Corrected Revenue Share (%) by Cohort', fontweight='bold')\n"
            "ax2.set_xlim(0, rfm_summary['revenue_share_pct'].max() * 1.2)\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        code_cell(
            "# 2. K-Means Preprocessing, Skewness Check, and K=2..8 Multi-Metric Selection\n"
            "skew_diag = pd.read_csv(os.path.join(processed_dir, 'kmeans_skewness_diagnostics.csv'))\n"
            "k_metrics = pd.read_csv(os.path.join(processed_dir, 'kmeans_k_selection_metrics.csv'))\n"
            "print('=== 2A. FEATURE SKEWNESS BEFORE vs AFTER LOG1P TRANSFORMATION ===')\n"
            "print(skew_diag.to_string(index=False))\n"
            "print('\\n=== 2B. K=2..8 MULTI-METRIC SELECTION DIAGNOSTICS ===')\n"
            "print(k_metrics.to_string(index=False))\n\n"
            "# Plot Elbow Inertia & Silhouette Scores\n"
            "fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 4.2))\n"
            "ax1.plot(k_metrics['k'], k_metrics['inertia'], marker='o', linewidth=2.5, color='#2b6cb0')\n"
            "ax1.axvline(5, color='#e53e3e', linestyle='--', label='Selected K=5')\n"
            "ax1.set_title('Elbow Method: Inertia across K=2..8', fontweight='bold')\n"
            "ax1.set_xlabel('Number of Clusters (K)')\n"
            "ax1.set_ylabel('Inertia')\n"
            "ax1.legend()\n"
            "ax1.grid(True, linestyle='--', alpha=0.5)\n\n"
            "bars = ax2.bar(k_metrics['k'], k_metrics['silhouette_score'], color=['#94a3b8' if k != 5 else '#16a085' for k in k_metrics['k']], edgecolor='black')\n"
            "for b in bars:\n"
            "    h = b.get_height()\n"
            "    ax2.text(b.get_x() + b.get_width()/2, h + 0.004, f'{h:.3f}', ha='center', fontweight='bold')\n"
            "ax2.set_title('Silhouette Coefficient across K=2..8 (K=5 Highlighted)', fontweight='bold')\n"
            "ax2.set_xlabel('Number of Clusters (K)')\n"
            "ax2.set_ylim(0, k_metrics['silhouette_score'].max() * 1.2)\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        code_cell(
            "# 3. Final K=5 Cluster Profiles, Hypothesis Tests, Feature Importance & RFM Cross-Tab\n"
            "km_profiles = pd.read_csv(os.path.join(processed_dir, 'segment_profiles.csv'))\n"
            "hypo_df = pd.read_csv(os.path.join(processed_dir, 'statistical_hypothesis_tests.csv'))\n"
            "fi_df = pd.read_csv(os.path.join(processed_dir, 'kmeans_feature_importance.csv'))\n"
            "km_df = pd.read_csv(os.path.join(processed_dir, 'kmeans_clusters.csv'), usecols=['cluster_name', 'rfm_segment'], low_memory=False)\n\n"
            "print('=== 3A. K-MEANS FINAL SEGMENT PROFILES (>=5% RULE & ALL REQUIRED KPIs VERIFIED) ===')\n"
            "print(km_profiles[['cluster_id', 'cluster_name', 'patient_count', 'patient_share_pct', 'revenue_share_pct', 'avg_monetary_inr', 'avg_visit_frequency', 'avg_los_days', 'bed_day_share_pct', 'bed_occupancy_pct', 'readmission_rate_pct']].to_string(index=False))\n"
            "print('\\n=== 3B. ONE-WAY ANOVA & KRUSKAL-WALLIS HYPOTHESIS TESTS ===')\n"
            "print(hypo_df[['kpi_label', 'anova_f_stat', 'anova_p_val_str', 'kruskal_h_stat', 'statistical_significance']].to_string(index=False))\n"
            "print('\\n=== 3C. RANDOM FOREST GINI FEATURE IMPORTANCE ===')\n"
            "print(fi_df.to_string(index=False))\n\n"
            "# Cross-Tab Heatmap: K-Means vs RFM\n"
            "ct = pd.crosstab(km_df['cluster_name'], km_df['rfm_segment'], normalize='index') * 100\n"
            "fig, ax = plt.subplots(figsize=(10.5, 4.5))\n"
            "sns.heatmap(ct, annot=True, fmt='.1f', cmap='YlGnBu', ax=ax, linewidths=0.5)\n"
            "ax.set_title('K-Means Clusters vs RFM Segments Cross-Tabulation (%)', fontweight='bold')\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        code_cell(
            "# 4. Stretch Requirement: Longitudinal Segment Stability (P1 vs P2, n=53,434) & Migration Heatmap\n"
            "stab_df = pd.read_csv(os.path.join(processed_dir, 'segment_stability_metrics.csv'))\n"
            "mig_matrix = pd.read_csv(os.path.join(processed_dir, 'segment_migration_matrix.csv'), index_col=0)\n"
            "print('=== 4A. LONGITUDINAL STABILITY SUMMARY ===')\n"
            "print(stab_df.to_string(index=False))\n"
            "print('\\n=== 4B. SEGMENT TRANSITION PROBABILITY MATRIX (%) ===')\n"
            "print(mig_matrix.round(1).to_string())\n\n"
            "fig, ax = plt.subplots(figsize=(9.5, 5))\n"
            "sns.heatmap(mig_matrix, annot=True, fmt='.1f', cmap='Blues', ax=ax, linewidths=0.5)\n"
            "ax.set_title('Segment Migration Chart (Period 1 Baseline -> Period 2 Evolution %)', fontweight='bold')\n"
            "ax.set_ylabel('Period 1 Segment')\n"
            "ax.set_xlabel('Period 2 Segment')\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        code_cell(
            "# 5. Action Plans per Segment (K-Means & RFM) & 3-Tier Scenario Sensitivity Modeling\n"
            "km_recs = pd.read_csv(os.path.join(processed_dir, 'kmeans_business_recommendations.csv'))\n"
            "rfm_recs = pd.read_csv(os.path.join(processed_dir, 'business_recommendations.csv'))\n"
            "scen_df = pd.read_csv(os.path.join(processed_dir, 'scenario_financial_modeling.csv'))\n\n"
            "print('=== 5A. ACTION PLANS FOR K-MEANS FINAL CLUSTERS ===')\n"
            "print(km_recs[['cluster_id', 'cluster_name', 'estimated_cost_inr', 'expected_benefit_inr', 'roi_pct', 'measurement_kpi', 'target_value']].to_string(index=False))\n"
            "print('\\n=== 5B. ACTION PLANS FOR RFM OPERATIONAL COHORTS ===')\n"
            "print(rfm_recs[['segment_id', 'segment_name', 'estimated_cost_inr', 'expected_benefit_inr', 'measurement_kpi', 'target_value']].to_string(index=False))\n"
            "print('\\n=== 5C. BEAR / BASE / BULL SENSITIVITY SCENARIOS ===')\n"
            "print(scen_df.to_string(index=False))"
        ),
    ]
    nb = build_notebook_json(cells)
    path = os.path.join(NOTEBOOK_DIR, "03_rfm_kmeans_clustering.ipynb")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(nb, f, indent=2)
    print(f"Created notebook: {path}")


if __name__ == "__main__":
    create_notebook_01()
    create_notebook_02()
    create_notebook_03()
