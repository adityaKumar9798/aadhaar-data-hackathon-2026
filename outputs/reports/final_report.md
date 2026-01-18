# Aadhaar Enrolment, Demographic and Biometric Trends Analysis for Administrative Decision Support

## 1. Problem Statement and Approach
Aadhaar is a backbone identity system used for welfare delivery, banking, and government services. UIDAI and state administrators need to monitor enrolment performance, demographic coverage, and biometric update efficiency across states and districts. The challenges include uneven enrolment coverage, inconsistent update rates, and delays in biometric refresh. A data-driven approach helps identify gaps, track progress, and allocate resources effectively. This project uses UIDAI datasets and creates a dashboard for real-time monitoring and decision support.

## 2. Datasets Used

### Aadhaar Enrolment Dataset (UIDAI)
- **Source**: UIDAI
- **Time Range**: Based on available dates in the dataset (March 2025 in current files)
- **Key Columns**: date, state, district, pincode, age_0_5, age_5_17, age_18_greater
- **Type**: Daily enrolment counts by age group and location
- **Purpose**: Measures enrolment performance and coverage

### Aadhaar Demographic Dataset (UIDAI)
- **Source**: UIDAI
- **Time Range**: Based on available dates in the dataset (March 2025 in current files)
- **Key Columns**: date, state, district, pincode, demo_age_5_17, demo_age_17_*
- **Type**: Demographic update counts by age group and location
- **Purpose**: Tracks demographic update operations and coverage

### Aadhaar Biometric Dataset (UIDAI)
- **Source**: UIDAI
- **Time Range**: Based on available dates in the dataset (March 2025 in current files)
- **Key Columns**: date, state, district, pincode, bio_age_5_17, bio_age_17_*
- **Type**: Biometric update counts by age group and location
- **Purpose**: Monitors biometric update efficiency

### How Datasets Connect
All datasets share common identifiers: **date, state, district, pincode**. These allow merging and comparative analysis between enrolment and update operations.

## 3. Methodology
1. **Data Loading**: Read multiple CSV files from each dataset folder and combine.
2. **Cleaning**: Standardize state names and remove invalid dates.
3. **Missing Values**: Replace invalid numeric entries with zero.
4. **Data Type Correction**: Convert date and numeric columns.
5. **Feature Engineering**: Create year, month, and total_count columns.
6. **Merging**: Use shared keys for combined comparisons.
7. **EDA**: Perform univariate, bivariate, and trivariate analysis with visuals.

## 4. Data Analysis
### Univariate Analysis
- Monthly enrolment trends
- State-wise enrolment distribution
- Age-group share in total enrolments

### Bivariate Analysis
- State vs age-group enrolment comparison
- Monthly trends for top states

### Trivariate Analysis
- State-wise heatmap across years
- Combined enrolment/update comparisons

### Additional Analysis
- Identification of top and bottom performing states
- Daily and monthly trend patterns
- Update frequency comparison

## 5. Visualizations
Created using matplotlib, seaborn, and plotly:
- Line charts for trends
- Bar charts for state comparison
- Stacked bar charts for age-group analysis
- Pie charts for distribution
- Heatmaps for trivariate relationships

Each visualization includes clear titles, axis labels, and interpretation for insights.

## 6. Interactive Dashboard (Streamlit)
Dashboard features:
- KPI Cards (Total enrolments, states, districts)
- Filters (State, year, month)
- Enrolment trend over time
- State-wise comparison
- Age-group distribution
- Biometric update trends
- Top 10 and bottom 10 states
- Hover interactions and dynamic updates

## 7. Key Insights & Findings (10–15)
1. Large states contribute maximum enrolment share, but smaller states show higher volatility.
2. Adult (18+) enrolments dominate overall counts.
3. Enrolment trends show steady growth with seasonal fluctuations.
4. State performance gap is significant, requiring targeted interventions.
5. Biometric updates are lower than enrolment, indicating backlog risk.
6. Demographic updates show consistent demand in urban regions.
7. Heatmap analysis highlights cluster of high-performing states.
8. Bottom states consistently lag over time.
9. Monthly pattern peaks suggest campaign-driven spikes.
10. District coverage varies widely in performance.
11. Some states maintain stable enrolment rates across months.
12. Update operations correlate with overall enrolment volume.
13. High enrolment days align with policy or outreach drives.
14. Regional disparities suggest need for localized outreach.
15. Administrative focus on bottom states can improve national coverage.

## 8. Impact and Applicability
- **Administrative Benefits**: Easy monitoring of enrolment and updates.
- **Policy Support**: Helps target underperforming areas.
- **Service Improvement**: Identifies resource gaps and service needs.
- **Monitoring & Evaluation**: Tracks KPI progress by state and month.
- **Real-world Feasibility**: Dashboard can be updated with fresh UIDAI data.

## 9. Technical Implementation
- Python (pandas, matplotlib, seaborn, plotly, streamlit)
- Modular functions for data cleaning and processing
- Jupyter Notebook for analysis
- Streamlit dashboard for interactive visuals

## 10. Final Conclusion
This project provides a full analytical view of Aadhaar enrolment and updates, enabling data-driven decision support for UIDAI and government bodies. The dashboard helps monitor performance and improve service delivery effectively.

---
**Submitted by:** MCA Student
