!pip install streamlit
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Logistics Performance Dashboard", layout="wide")

BASE_PATH = "/content/drive/MyDrive/Dashboard_Project/data/processed/"

data_df = pd.read_parquet(BASE_PATH + "data_clean.parquet")
kpi_df = pd.read_parquet(BASE_PATH + "kpi_tables.parquet")

# ---------------- FILTERS ---------------- #
st.sidebar.header("Filters")

branches = st.sidebar.multiselect(
    "Branch",
    sorted(data_df['Branch'].unique()),
    default=data_df['Branch'].unique()
)

load_type = st.sidebar.multiselect(
    "Load Type",
    data_df['Load Type'].unique(),
    default=data_df['Load Type'].unique()
)

ownership = st.sidebar.multiselect(
    "Ownership",
    data_df['Owner Ship'].unique(),
    default=data_df['Owner Ship'].unique()
)

filtered_df = data_df[
    (data_df['Branch'].isin(branches)) &
    (data_df['Load Type'].isin(load_type)) &
    (data_df['Owner Ship'].isin(ownership))
]

# ---------------- KPI TABLE ---------------- #
st.subheader("Target vs Actual – Branchwise")
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Logistics Performance Dashboard",
    layout="wide"
)

# ✅ RELATIVE PATH (DEPLOYMENT SAFE)
BASE_PATH = "data/processed/"

# Load data
data_df = pd.read_parquet(BASE_PATH + "data_clean.parquet")
kpi_df = pd.read_parquet(BASE_PATH + "kpi_tables.parquet")

# ---------------- FILTERS ---------------- #
st.sidebar.header("Filters")

branches = st.sidebar.multiselect(
    "Branch",
    sorted(data_df['Branch'].unique()),
    default=data_df['Branch'].unique()
)

load_type = st.sidebar.multiselect(
    "Load Type",
    data_df['LoadType'].unique(),
    default=data_df['LoadType'].unique()
)

ownership = st.sidebar.multiselect(
    "Ownership",
    data_df['Ownership'].unique(),
    default=data_df['Ownership'].unique()
)

filtered_df = data_df[
    (data_df['Branch'].isin(branches)) &
    (data_df['LoadType'].isin(load_type)) &
    (data_df['Ownership'].isin(ownership))
]

# ---------------- KPI TABLE ---------------- #
st.subheader("Target vs Actual – Branchwise")

st.dataframe(
    kpi_df[['Branch','Actual_Tonnage','Actual_Amount',
            'Tonnage_Ach_%','Amount_Ach_%']],
    use_container_width=True
)

# ---------------- BAR CHART ---------------- #
st.subheader("Branchwise Tonnage Comparison")

fig1 = px.bar(
    filtered_df.groupby('Branch')['Act.weight(Main)'].sum().reset_index(),
    x='Branch',
    y='Act.weight(Main)'
)
st.plotly_chart(fig1, use_container_width=True)

# ---------------- OWN vs HIRE ---------------- #
st.subheader("Own vs Hire – Tonnage")

own_hire = filtered_df.groupby('Ownership')['Act.weight(Main)'].sum().reset_index()

fig2 = px.bar(
    own_hire,
    x='Ownership',
    y='Act.weight(Main)',
    color='Ownership'
)
st.plotly_chart(fig2, use_container_width=True)

# ---------------- AMOUNT ---------------- #
st.subheader("Amount – Branchwise")

fig3 = px.bar(
    filtered_df.groupby('Branch')['Consignment Freight Amount'].sum().reset_index(),
    x='Branch',
    y='Consignment Freight Amount'
)
st.plotly_chart(fig3, use_container_width=True)
