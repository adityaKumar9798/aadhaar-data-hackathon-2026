import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Aadhaar Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@400;500;700&display=swap');

        html, body, [class*="css"] {
            font-family: 'DM Sans', sans-serif;
        }

        .app-hero {
            background: linear-gradient(120deg, #0f2a3d, #1a5b5b);
            padding: 2.2rem 2.4rem;
            border-radius: 18px;
            color: #f7f7f2;
            box-shadow: 0 18px 40px rgba(15, 42, 61, 0.25);
            margin-bottom: 1.6rem;
        }

        .app-hero h1 {
            font-family: 'DM Serif Display', serif;
            font-size: 2.4rem;
            margin-bottom: 0.4rem;
        }

        .app-hero p {
            font-size: 1rem;
            opacity: 0.85;
            margin: 0;
        }

        .kpi-card {
            background: #f5f7f4;
            border-radius: 16px;
            padding: 1.2rem 1.4rem;
            box-shadow: 0 12px 24px rgba(15, 42, 61, 0.08);
            border: 1px solid rgba(15, 42, 61, 0.08);
        }

        .kpi-card h3 {
            margin: 0;
            font-size: 0.9rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: #466060;
        }

        .kpi-card h2 {
            margin: 0.35rem 0 0;
            font-size: 1.8rem;
            color: #0f2a3d;
        }

        .section-title {
            font-family: 'DM Serif Display', serif;
            font-size: 1.6rem;
            color: #0f2a3d;
            margin-top: 1.4rem;
            margin-bottom: 0.6rem;
        }

        .section-subtitle {
            color: #567070;
            margin-bottom: 1rem;
        }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="app-hero">
        <h1>Aadhaar Enrolment, Demographic & Biometric Analytics</h1>
        <p>Government-style monitoring dashboard for enrolment performance, demographic coverage, and biometric update efficiency.</p>
    </div>
    """,
    unsafe_allow_html=True
)

@st.cache_data
def load_data():
    enrolment = pd.read_csv("outputs/processed_enrolment_data.csv", parse_dates=['date'])
    demographic = pd.read_csv("outputs/processed_demographic_data.csv", parse_dates=['date'])
    biometric = pd.read_csv("outputs/processed_biometric_data.csv", parse_dates=['date'])
    return enrolment, demographic, biometric

try:
    enrolment_df, demographic_df, biometric_df = load_data()
except Exception:
    st.error("Processed data not found. Please run aadhaar_analysis.ipynb first to generate outputs.")
    st.stop()

st.sidebar.header("Filters")

state_options = sorted(enrolment_df['state'].dropna().unique())
year_options = sorted(enrolment_df['year'].dropna().unique())
month_options = sorted(enrolment_df['month'].dropna().unique())

selected_states = st.sidebar.multiselect("Select State", state_options, default=state_options[:5])
selected_years = st.sidebar.multiselect("Select Year", year_options, default=year_options)
selected_months = st.sidebar.multiselect("Select Month", month_options, default=month_options)

filtered = enrolment_df[
    (enrolment_df['state'].isin(selected_states)) &
    (enrolment_df['year'].isin(selected_years)) &
    (enrolment_df['month'].isin(selected_months))
]

kpi_total = int(filtered['total_count'].sum())
kpi_states = int(filtered['state'].nunique())
kpi_districts = int(filtered['district'].nunique())

st.markdown("<div class='section-title'>Key Performance Snapshot</div>", unsafe_allow_html=True)
st.markdown("<div class='section-subtitle'>Live metrics based on the selected filters.</div>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(
        f"""
        <div class="kpi-card">
            <h3>Total Enrolments</h3>
            <h2>{kpi_total:,}</h2>
        </div>
        """,
        unsafe_allow_html=True
    )
with col2:
    st.markdown(
        f"""
        <div class="kpi-card">
            <h3>States Covered</h3>
            <h2>{kpi_states}</h2>
        </div>
        """,
        unsafe_allow_html=True
    )
with col3:
    st.markdown(
        f"""
        <div class="kpi-card">
            <h3>Districts Covered</h3>
            <h2>{kpi_districts}</h2>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("<div class='section-title'>Enrolment Trend Over Time</div>", unsafe_allow_html=True)
st.markdown("<div class='section-subtitle'>Monthly trend based on filtered states and time period.</div>", unsafe_allow_html=True)
monthly = filtered.groupby(['year', 'month'])['total_count'].sum().reset_index()
monthly['date'] = pd.to_datetime(monthly['year'].astype(str) + '-' + monthly['month'].astype(str) + '-01')
fig = px.line(
    monthly,
    x='date',
    y='total_count',
    title=None,
    template='plotly_white'
)
st.plotly_chart(fig, use_container_width=True)

st.markdown("<div class='section-title'>State-wise Comparison</div>", unsafe_allow_html=True)
st.markdown("<div class='section-subtitle'>Overall enrolment volume by state.</div>", unsafe_allow_html=True)
state_counts = filtered.groupby('state')['total_count'].sum().reset_index().sort_values('total_count', ascending=False)
fig = px.bar(
    state_counts,
    x='total_count',
    y='state',
    orientation='h',
    title=None,
    template='plotly_white',
    color_discrete_sequence=['#0f2a3d']
)
st.plotly_chart(fig, use_container_width=True)

st.markdown("<div class='section-title'>Age-group Distribution</div>", unsafe_allow_html=True)
st.markdown("<div class='section-subtitle'>Share of enrolments across age brackets.</div>", unsafe_allow_html=True)
age_cols = ['age_0_5', 'age_5_17', 'age_18_greater']
age_totals = filtered[age_cols].sum().reset_index()
age_totals.columns = ['Age Group', 'Count']
fig = px.pie(
    age_totals,
    values='Count',
    names='Age Group',
    title=None,
    hole=0.35,
    color_discrete_sequence=['#1a5b5b', '#5aa9a9', '#c6e0d7']
)
st.plotly_chart(fig, use_container_width=True)

st.markdown("<div class='section-title'>Gender Distribution</div>", unsafe_allow_html=True)
st.markdown("<div class='section-subtitle'>Conditional view (only if gender columns exist).</div>", unsafe_allow_html=True)
possible_gender_cols = [
    col for col in enrolment_df.columns
    if col.lower() in ['male', 'female', 'others', 'other', 'transgender']
]
if possible_gender_cols:
    gender_totals = filtered[possible_gender_cols].sum().reset_index()
    gender_totals.columns = ['Gender', 'Count']
    fig = px.pie(
        gender_totals,
        values='Count',
        names='Gender',
        title=None,
        hole=0.35,
        color_discrete_sequence=['#0f2a3d', '#5f8f8f', '#b7c4c4']
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("Gender-wise columns are not available in the current UIDAI dataset files.")

st.markdown("<div class='section-title'>Biometric Update Trends</div>", unsafe_allow_html=True)
st.markdown("<div class='section-subtitle'>Monthly biometric updates based on selected filters.</div>", unsafe_allow_html=True)
bio_filtered = biometric_df[
    (biometric_df['state'].isin(selected_states)) &
    (biometric_df['year'].isin(selected_years)) &
    (biometric_df['month'].isin(selected_months))
]
bio_monthly = bio_filtered.groupby(['year', 'month'])['total_count'].sum().reset_index()
bio_monthly['date'] = pd.to_datetime(bio_monthly['year'].astype(str) + '-' + bio_monthly['month'].astype(str) + '-01')
fig = px.line(
    bio_monthly,
    x='date',
    y='total_count',
    title=None,
    template='plotly_white',
    color_discrete_sequence=['#1a5b5b']
)
st.plotly_chart(fig, use_container_width=True)

st.markdown("<div class='section-title'>Top & Bottom Performing States</div>", unsafe_allow_html=True)
st.markdown("<div class='section-subtitle'>Comparing best and worst performing states in the current filter scope.</div>", unsafe_allow_html=True)
col_top, col_bottom = st.columns(2)
with col_top:
    top10 = state_counts.head(10)
    fig = px.bar(
        top10,
        x='total_count',
        y='state',
        orientation='h',
        title='Top 10 States',
        template='plotly_white',
        color_discrete_sequence=['#0f2a3d']
    )
    st.plotly_chart(fig, use_container_width=True)
with col_bottom:
    bottom10 = state_counts.tail(10)
    fig = px.bar(
        bottom10,
        x='total_count',
        y='state',
        orientation='h',
        title='Bottom 10 States',
        template='plotly_white',
        color_discrete_sequence=['#5f8f8f']
    )
    st.plotly_chart(fig, use_container_width=True)

st.caption("Dashboard built for academic project submission (UIDAI Aadhaar datasets).")
