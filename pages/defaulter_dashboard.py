import streamlit as st
import pandas as pd
from supabase_client import supabase

st.title("⚠️ Defaulter Detection")

attendance = supabase.table("attendance").select("*").execute()
students = supabase.table("students").select("*").execute()

attendance_df = pd.DataFrame(attendance.data)
students_df = pd.DataFrame(students.data)

if attendance_df.empty:
    st.warning("No attendance records")

else:

    attendance_counts = attendance_df.groupby("student_id").size().reset_index(name="classes_attended")

    total_classes = len(attendance_df["class_id"].unique())

    attendance_counts["attendance_percentage"] = (
        attendance_counts["classes_attended"] / total_classes
    ) * 100

    result = attendance_counts.merge(students_df, on="student_id")

    st.dataframe(result[["name", "email", "attendance_percentage"]])

    defaulters = result[result["attendance_percentage"] < 75]

    st.subheader("Defaulters")

    st.dataframe(defaulters[["name", "email", "attendance_percentage"]])