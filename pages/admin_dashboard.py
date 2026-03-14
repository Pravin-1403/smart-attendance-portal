import streamlit as st
import random
import string
import qrcode
import io
from datetime import datetime, timedelta
from supabase_client import supabase

st.set_page_config(layout="wide")

st.title("👨‍🏫 Teacher Dashboard")

col1, col2 = st.columns(2)

with col1:
    subject = st.text_input("Subject")

with col2:
    teacher = st.text_input("Teacher")

if st.button("Generate Attendance Code"):

    code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))

    expiry = datetime.now() + timedelta(minutes=10)

    supabase.table("classes").insert({
        "subject": subject,
        "teacher": teacher,
        "attendance_code": code,
        "expiry_time": expiry.isoformat()
    }).execute()

    st.success(f"Code Generated: {code}")

    qr_link = f"http://localhost:8501/?code={code}"

    qr_img = qrcode.make(qr_link)

    buf = io.BytesIO()
    qr_img.save(buf)
    buf.seek(0)

    st.image(buf, caption="Scan QR to mark attendance")