import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

# Set page config
st.set_page_config(
    page_title="Telco Churn Pro Dashboard",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for premium look
st.markdown("""
    <style>
    .main {
        background-color: #f0f2f6;
    }
    .stMetric {
        background-color: #000000;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 8px 16px rgba(0, 0, 0, 0.05);
        border: 1px solid #e5e7eb;
    }
    h1, h2, h3 {
        color: #1e3a8a;
        font-family: 'Inter', sans-serif;
    }
    .stButton>button {
        border-radius: 8px;
        background-color: #3b82f6;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

@st.cache_data
def load_data():
    df = pd.read_csv('cleaned_telco_churn_data.csv')
    # Map churn for better display
    df['Churn Status'] = df['churn_label'].map({'Yes': 'Churned', 'No': 'Stayed'})
    return df

df_raw = load_data()

# --- SIDEBAR FILTERS ---
st.sidebar.title("🛠️ Global Filters")
st.sidebar.markdown("Filter the entire dashboard data:")

# City Filter
cities = sorted(df_raw['city'].unique())
selected_cities = st.sidebar.multiselect("Select Cities", cities, default=[])

# Contract Filter
contracts = df_raw['contract'].unique()
selected_contracts = st.sidebar.multiselect("Contract Type", contracts, default=list(contracts))

# Gender Filter
genders = df_raw['gender'].unique()
selected_genders = st.sidebar.multiselect("Gender", genders, default=list(genders))

# Tenure Slider
min_tenure, max_tenure = int(df_raw['tenure'].min()), int(df_raw['tenure'].max())
tenure_range = st.sidebar.slider("Tenure (Months)", min_tenure, max_tenure, (min_tenure, max_tenure))

# Apply Filters
df = df_raw.copy()
if selected_cities:
    df = df[df['city'].isin(selected_cities)]
if selected_contracts:
    df = df[df['contract'].isin(selected_contracts)]
if selected_genders:
    df = df[df['gender'].isin(selected_genders)]
df = df[(df['tenure'] >= tenure_range[0]) & (df['tenure'] <= tenure_range[1])]

st.sidebar.markdown("---")
page = st.sidebar.radio("📊 Dashboard Pages", 
    ["Overview", "Geographic Analysis", "Demographics", "Services", "Financials", "Churn Reasons"])

# --- SIDEBAR GUIDE ---
st.sidebar.markdown("---")
with st.sidebar.expander("📖 How to use this Dashboard"):
    st.markdown("""
    **1. Use Global Filters:** Adjust the sidebar filters to see how specific segments (e.g., Senior Citizens in Los Angeles) behave.
    
    **2. Observe the 'Delta':** In the Overview, the red/green numbers show how the current filtered segment compares to the company average.
    
    **3. Hover for Details:** All charts are interactive. Hover over bars or points to see exact values and additional metadata.
    """)

# --- HEADER ---
st.title("🚀 Telco Customer Churn Pro Analytics")
st.markdown(f"Currently analyzing **{len(df):,}** customers based on filters.")
st.markdown("---")

if page == "Overview":
    st.header("📈 Executive Summary")
    
    # Top Metrics
    col1, col2, col3, col4 = st.columns(4)
    total_customers = len(df)
    churn_rate = (df['churn_label'] == 'Yes').mean() * 100 if total_customers > 0 else 0
    total_revenue = df['total_revenue'].sum()
    avg_satisfaction = df['satisfaction_score'].mean()

    col1.metric("Filtered Customers", f"{total_customers:,}")
    col2.metric("Churn Rate", f"{churn_rate:.1f}%", delta=f"{(churn_rate-26.5):.1f}%", delta_color="inverse")
    col3.metric("Total Revenue", f"${total_revenue/1e6:.2f}M")
    col4.metric("Avg Satisfaction", f"{avg_satisfaction:.2f} / 5")

    col_a, col_b = st.columns([2, 1])
    
    with col_a:
        st.markdown("### Tenure vs Monthly Charges (Colored by Churn)")
        fig_scatter = px.scatter(df, x="tenure", y="monthly_charges", color="Churn Status",
                                hover_data=['city', 'contract'],
                                color_discrete_map={'Stayed': '#3b82f6', 'Churned': '#ef4444'},
                                opacity=0.6, title="Tenure vs Spending Patterns")
        st.plotly_chart(fig_scatter, width='stretch')
    with col_b:
        st.markdown("### Churn Distribution")
        fig_churn = px.pie(df, names='Churn Status', hole=0.6, 
                           color_discrete_sequence=['#3b82f6', '#ef4444'])
        st.plotly_chart(fig_churn, width='stretch')

    with st.expander("💡 Analysis Guide: Overview"):
        st.markdown("""
        ### Understanding the Baseline
        *   **Churn Rate:** The percentage of customers who left in the last month. A rate above 20% is typically considered high in Telco.
        *   **Tenure vs Charges:** Notice how churned customers (red) are often clustered in the 'low tenure' and 'high monthly charges' area. This suggests that expensive plans for new customers are a major risk.
        *   **Satisfaction Score:** A score below 3 is a strong leading indicator of future churn.
        """)

elif page == "Geographic Analysis":
    st.header("🗺️ Geographic Churn Distribution")
    
    st.markdown("### Customer Map")
    # Simple map using st.map or plotly for more control
    fig_map = px.scatter_mapbox(df, lat="latitude", lon="longitude", color="Churn Status", 
                               size="monthly_charges", hover_name="city",
                               color_discrete_map={'Stayed': '#3b82f6', 'Churned': '#ef4444'},
                               zoom=5, height=600, mapbox_style="carto-positron")
    st.plotly_chart(fig_map, width='stretch')

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Top 10 Cities by Churn Rate")
        city_churn = df.groupby('city')['churn_value'].mean().sort_values(ascending=False).head(10).reset_index()
        fig_city = px.bar(city_churn, x='churn_value', y='city', orientation='h',
                         color='churn_value', color_continuous_scale='Reds',
                         labels={'churn_value': 'Churn Rate'})
        st.plotly_chart(fig_city, width='stretch')
    
    with col2:
        st.markdown("### Population Density vs Churn")
        fig_pop = px.scatter(df.groupby('city').agg({'total_population': 'first', 'churn_value': 'mean'}).reset_index(),
                            x='total_population', y='churn_value', hover_name='city',
                            title="City Population vs Churn Rate")
        st.plotly_chart(fig_pop, width='stretch')

    st.info("""
    **📍 Geographic Insight:** High-churn cities often correlate with areas where competitors have recently expanded. 
    If you see high churn in low-population cities, it may indicate service reliability issues in rural areas.
    """)

elif page == "Demographics":
    st.header("👥 Demographic Deep Dive")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_age = px.histogram(df, x="age", color="Churn Status", nbins=20,
                              color_discrete_map={'Stayed': '#3b82f6', 'Churned': '#ef4444'},
                              title="Age Distribution and Churn")
        st.plotly_chart(fig_age, width='stretch')
        
        fig_senior = px.sunburst(df, path=['senior_citizen', 'gender', 'Churn Status'], 
                                title="Seniority & Gender Churn Hierarchy")
        st.plotly_chart(fig_senior, width='stretch')

    with col2:
        fig_depend = px.histogram(df, x="number_of_dependents", color="Churn Status",
                                 color_discrete_map={'Stayed': '#3b82f6', 'Churned': '#ef4444'},
                                 title="Churn by Number of Dependents")
        st.plotly_chart(fig_depend, width='stretch')
        
        fig_married = px.histogram(df, x="married", color="Churn Status", barmode="group",
                                  color_discrete_map={'Stayed': '#3b82f6', 'Churned': '#ef4444'},
                                  title="Marital Status Impact")
        st.plotly_chart(fig_married, width='stretch')

    with st.expander("💡 Analysis Guide: Demographics"):
        st.markdown("""
        ### Demographic Risk Factors
        *   **Senior Citizens:** Often have higher churn rates if they find the technology difficult to use or if they are on fixed incomes sensitive to price hikes.
        *   **Dependents:** Customers with families/dependents tend to be more 'sticky' (lower churn) because switching services is more disruptive for a whole household.
        *   **Age:** Younger customers (under 30) are often more likely to switch for better 'Offers' or 'Promotions'.
        """)

elif page == "Services":
    st.header("🌐 Service Portfolio Analysis")
    
    # Interactive Service Selector
    service_cols = ['online_security', 'online_backup', 'device_protection', 'premium_tech_support', 'streaming_tv', 'streaming_movies']
    selected_service = st.selectbox("Select Service to Analyze", service_cols)
    
    fig_serv = px.histogram(df, x=selected_service, color="Churn Status", barmode="group",
                           color_discrete_map={'Stayed': '#3b82f6', 'Churned': '#ef4444'},
                           title=f"Impact of {selected_service.replace('_', ' ').title()} on Churn")
    st.plotly_chart(fig_serv, width='stretch')

    col1, col2 = st.columns(2)
    with col1:
        fig_int = px.histogram(df, x="internet_type", color="Churn Status", barmode="group",
                              color_discrete_map={'Stayed': '#3b82f6', 'Churned': '#ef4444'},
                              title="Internet Type Risk")
        st.plotly_chart(fig_int, width='stretch')
    
    with col2:
        fig_multi = px.histogram(df, x="multiple_lines", color="Churn Status", barmode="group",
                                color_discrete_map={'Stayed': '#3b82f6', 'Churned': '#ef4444'},
                                title="Multiple Lines Usage")
        st.plotly_chart(fig_multi, width='stretch')

    st.warning("""
    **⚠️ The Fiber Optic Paradox:** Notice that Fiber Optic customers often have HIGHER churn than DSL. 
    While Fiber is faster, it is also more expensive. High churn here suggests customers are not seeing enough value for the premium price.
    """)

elif page == "Financials":
    st.header("💰 Financial Performance")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_rev = px.histogram(df, x="total_revenue", color="Churn Status", 
                              marginal="box", title="Total Revenue Distribution")
        st.plotly_chart(fig_rev, width='stretch')

    with col2:
        fig_cltv = px.violin(df, y="cltv", x="Churn Status", color="Churn Status", box=True,
                            color_discrete_map={'Stayed': '#3b82f6', 'Churned': '#ef4444'},
                            title="Customer Lifetime Value (CLTV) by Status")
        st.plotly_chart(fig_cltv, width='stretch')
    
    st.markdown("### Revenue by Contract Type")
    fig_contract_rev = px.bar(df.groupby('contract')['total_revenue'].sum().reset_index(), 
                             x='contract', y='total_revenue', color='contract',
                             title="Total Revenue by Contract Type")
    st.plotly_chart(fig_contract_rev, width='stretch')

    with st.expander("💡 Analysis Guide: Financials"):
        st.markdown("""
        ### Money Matters
        *   **CLTV (Customer Lifetime Value):** High CLTV customers who are at risk of churn should be your #1 priority for retention offers.
        *   **Contract Type:** Month-to-month contracts provide high flexibility for customers but zero security for the business. Converting these to 1-year contracts is the most effective way to reduce churn.
        *   **Monthly Charges:** There is often a 'tipping point' (e.g., $70/month) where churn increases drastically.
        """)

elif page == "Churn Reasons":
    st.header("❓ Churn Root Cause Analysis")
    
    churned_df = df[df['churn_label'] == 'Yes']
    
    if len(churned_df) > 0:
        col1, col2 = st.columns(2)
        
        with col1:
            reason_counts = churned_df['churn_reason'].value_counts().reset_index()
            reason_counts.columns = ['Reason', 'Count']
            fig_reasons = px.bar(reason_counts.head(15), x='Count', y='Reason', orientation='h',
                                color='Count', color_continuous_scale='YlOrRd',
                                title="Top 15 Specific Churn Reasons")
            st.plotly_chart(fig_reasons, width='stretch')
            
        with col2:
            cat_counts = churned_df['churn_category'].value_counts().reset_index()
            cat_counts.columns = ['Category', 'Count']
            fig_cat = px.pie(cat_counts, names='Category', values='Count', hole=0.4,
                            title="Churn Categories")
            st.plotly_chart(fig_cat, width='stretch')
            
        fig_score = px.scatter(churned_df, x="satisfaction_score", y="churn_score", 
                              color="churn_category", size="monthly_charges",
                              hover_data=['churn_reason'],
                              title="Churn Score vs Satisfaction (Churned Customers Only)")
        st.plotly_chart(fig_score, width='stretch')

        st.success("""
        **🎯 Strategic Action:** Use the 'Top Reasons' chart to prioritize business fixes. 
        If 'Competitor' is the top reason, review your pricing. If 'Attitude of Support' is high, invest in staff training.
        """)
    else:
        st.warning("No churned customers found in the current filtered data.")

# Footer
st.markdown("---")
st.markdown("Developed by Antigravity AI | Telco Churn Intelligence Platform 2026")

