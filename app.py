import streamlit as st
import pandas as pd
import sqlite3

conn = sqlite3.connect("attendance.db")

st.title("📊 Smart Attendance Dashboard")

df = pd.read_sql("SELECT * FROM attendance", conn)

if df.empty:
    st.warning("No attendance data yet")
else:
    st.subheader("All Records")
    st.dataframe(df)

    st.subheader("Person-wise Count")
    st.bar_chart(df['name'].value_counts())

    st.subheader("Daily Attendance")
    df['date'] = pd.to_datetime(df['date'])
    daily = df.groupby(df['date']).size()
    st.line_chart(daily)