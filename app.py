import streamlit as st
from datetime import datetime
from supabase_client import supabase

st.set_page_config(page_title="Smart Attendance Portal", layout="wide")

st.title("📚 Smart Attendance Portal")

st.markdown("### Mark Attendance")

query_params = st.query_params
default_code = query_params.get("code", "")

col1, col2 = st.columns(2)

with col1:
    email = st.text_input("Student Email")

with col2:
    code = st.text_input("Attendance Code", value=default_code)

if st.button("Mark Attendance", use_container_width=True):

    student = supabase.table("students").select("*").eq("email", email.strip()).execute()

    if not student.data:
        st.error("Student not found")

    else:
        class_data = supabase.table("classes").select("*").eq("attendance_code", code.strip()).execute()

        if not class_data.data:
            st.error("Invalid code")

        else:

            expiry = class_data.data[0]["expiry_time"]

            if datetime.fromisoformat(expiry) < datetime.now():
                st.error("Code expired")

            else:

                student_id = student.data[0]["student_id"]
                class_id = class_data.data[0]["class_id"]

                existing = supabase.table("attendance")\
                    .select("*")\
                    .eq("student_id", student_id)\
                    .eq("class_id", class_id)\
                    .execute()

                if existing.data:
                    st.warning("Attendance already recorded")

                else:
                    supabase.table("attendance").insert({
                        "student_id": student_id,
                        "class_id": class_id,
                        "status": "Present"
                    }).execute()

                    st.success("Attendance marked successfully ✅")