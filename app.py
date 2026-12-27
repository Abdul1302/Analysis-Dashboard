# app.py - Streamlit user interface for the dashboard

import streamlit as st  # Build the web UI

from data import load_data  # Load the CSV file
from filters import sidebar_filters  # Sidebar filters
from processing import clean_data  # Clean the data

# Page settings (browser tab title and full-width layout)
st.set_page_config(page_title="COVID-19 Dashboard", layout="wide")
st.title("📊 COVID-19 Analysis Dashboard")

# Cache the data so the CSV is not re-read on every interaction
get_data = st.cache_data(load_data)

# Load the data, then clean it
df = clean_data(get_data())

# Apply the sidebar filters
filtered_df = sidebar_filters(df)

# Stop if the selected filters return no rows
if filtered_df.empty:
    st.warning("No data found for the selected filters.")
    st.stop()

# Show the filtered data
st.subheader(f"Filtered Data ({len(filtered_df):,} rows)")
st.dataframe(filtered_df, use_container_width=True)