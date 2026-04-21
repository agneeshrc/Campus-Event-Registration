import pandas as pd
import streamlit as st

st.set_page_config(page_title="Campus Event Dashboard", layout="wide")

st.title("🎓 Campus Event Registration Dashboard")

# Load data
df = pd.read_csv("data/processed/cleaned.csv")

# Sidebar filters
st.sidebar.header("Filters")

event_filter = st.sidebar.multiselect(
    "Select Event",
    options=df["event_name"].unique(),
    default=df["event_name"].unique()
)

dept_filter = st.sidebar.multiselect(
    "Select Department",
    options=df["department"].unique(),
    default=df["department"].unique()
)

filtered_df = df[
    (df["event_name"].isin(event_filter)) &
    (df["department"].isin(dept_filter))
]

# Show data
st.subheader("📄 Sample Data")
st.dataframe(filtered_df.head(20))

# Metrics
st.subheader("📊 Key Metrics")

col1, col2 = st.columns(2)

col1.metric("Total Registrations", len(filtered_df))
col2.metric("Unique Events", filtered_df["event_name"].nunique())

# Charts
st.subheader("📈 Event-wise Registrations")
st.bar_chart(filtered_df["event_name"].value_counts())

st.subheader("🏫 Department-wise Participation")
st.bar_chart(filtered_df["department"].value_counts())

st.subheader("📅 Registrations Over Time")
st.line_chart(filtered_df.groupby("date").size())