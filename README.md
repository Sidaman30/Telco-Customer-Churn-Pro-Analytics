# Telco Customer Churn Analysis

This project provides a comprehensive Exploratory Data Analysis (EDA) and actionable insights for the Telco Customer Churn dataset. The analysis is contained within a Jupyter Notebook (`comprehensive_analysis.ipynb`) and covers everything from data ingestion to business recommendations.

## 📊 Project Overview

The primary objective is to identify the key drivers of customer attrition (churn) and develop data-driven strategies to improve retention. The dataset is unified from six different sources containing demographic, geographic, service, and financial information.

## 📂 Data Structure

The analysis unifies the following data files:
- **Customer_Info.csv**: Demographics (Gender, Age, Partner, Dependents).
- **Location_Data.csv**: Geographic data (City, Zip Code, Latitude/Longitude).
- **Online_Services.csv**: Internet services (Security, Backup, Streaming).
- **Payment_Info.csv**: Contract details, Payment methods, Charges.
- **Service_Options.csv**: Tenure, Phone service, Referrals.
- **Status_Analysis.csv**: Churn labels, Churn scores, CLTV, and Churn reasons.

## 🛠️ Analysis Workflow

### 1. Data Integration & Cleaning
- **Merging**: Unified 7,043 customer records across 6 datasets using `customer_id`.
- **Cleaning**: Handled missing values using median imputation for numeric fields and corrected column naming inconsistencies.
- **Preprocessing**: Converted categorical strings into numerical formats and ensured correct data types for financial metrics.

### 2. Exploratory Data Analysis (EDA)
- **Baseline Metrics**: Established the overall churn rate (approx. 26.5%).
- **Demographic Insights**: Identified that senior citizens and customers without dependents are at a higher risk.
- **Service Patterns**: Discovered that Fiber Optic users have a significantly higher churn rate compared to DSL users.
- **Contract Analysis**: Confirmed that "Month-to-Month" contracts are the primary predictor of churn.

### 3. Statistical & Visual Insights
- **Correlation Analysis**: Quantified the relationship between monthly charges, tenure, and churn.
- **Geographic Trends**: Identified specific cities with outlier churn rates.
- **Churn Reasons**: Analyzed qualitative feedback to identify "Competitor Offers" and "Support Attitude" as top pain points.

## 💡 Key Recommendations

- **Contract Migration**: Incentivize Month-to-Month customers to switch to 1-year or 2-year contracts.
- **Service Bundling**: Offer "Online Security" and "Tech Support" as bundled value-adds, as these services correlate with higher retention.
- **Targeted Retention**: Focus on high-CLTV (Customer Lifetime Value) individuals who show high "Churn Scores" for proactive outreach.

## 🚀 How to Use

1.  **Open the Notebook**: Open `comprehensive_analysis.ipynb` in VS Code or Jupyter Lab.
2.  **Run All Cells**: The notebook is self-contained. It will load the CSV files from the local directory and generate all visualizations.
3.  **Review Results**: Scroll to the bottom of the notebook for the detailed Business Impact and Recommendation summary.

---
*Note: If you encounter a "Webview Error" when opening the notebook, use the `comprehensive_analysis_clean.ipynb` version which contains the same code without large pre-rendered images.*
