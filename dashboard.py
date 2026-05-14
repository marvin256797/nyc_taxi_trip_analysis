import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(page_title="Trip Data Dashboard")

conn = sqlite3.connect("transform/trip_pipeline/trip_data.db")

st.title("📊 NYC Taxi Trip Analysis")

tab1, tab2 = st.tabs(["Daily Stats", "Raw Sample"])

with tab1:
    df_stats = pd.read_sql("SELECT * FROM daily_trip_stats", conn)
    st.subheader("Daily aggregates")
    st.dataframe(df_stats)
    st.line_chart(df_stats, x="pickup_date", y="total_trips")

with tab2:
    df_raw = pd.read_sql("SELECT * FROM raw_trips LIMIT 100", conn)
    st.subheader("First 100 raw trips")
    st.dataframe(df_raw)

conn.close()