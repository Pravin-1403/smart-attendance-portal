import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from supabase_client import supabase

st.set_page_config(layout="wide")

st.title("📊 Attendance Analytics Dashboard")

attendance = supabase.table("attendance").select("*").execute()
df = pd.DataFrame(attendance.data)

if df.empty:
    st.warning("No attendance data")
else:

    total = len(df)
    present = len(df[df["status"] == "Present"])
    absent = total - present

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Records", total)
    c2.metric("Present", present)
    c3.metric("Attendance %", f"{(present/total)*100:.2f}%")

    st.divider()

    st.subheader("Attendance Distribution")

    fig, ax = plt.subplots()

    df["status"].value_counts().plot(kind="bar", ax=ax)

    st.pyplot(fig)

    st.subheader("Download Report")

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download CSV",
        csv,
        "attendance_report.csv",
        "text/csv"
    )