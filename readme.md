# Smart Attendance Portal

A **Smart Attendance Management System** built using **Python, Streamlit, and Supabase**.
This system allows teachers to generate attendance codes and students to mark their attendance securely through a web portal.

## Project Overview

The Smart Attendance Portal simplifies classroom attendance by replacing manual attendance systems with a **digital, cloud-based solution**.
Teachers can generate attendance codes and students can mark their attendance using those codes.

The system also provides **analytics dashboards and defaulter detection** based on attendance percentage.

## Features
* Student Attendance Portal
* Teacher Dashboard for generating attendance codes
* QR Code based attendance system
* Attendance analytics dashboard
* CSV export for attendance reports
* Defaulter student detection
* AI-based recommendations for low attendance
* Cloud database using Supabase
* 
## Tech Stack

| Technology | Usage               |
| ---------- | ------------------- |
| Python     | Backend logic       |
| Streamlit  | Web interface       |
| Supabase   | Cloud database      |
| Pandas     | Data analysis       |
| Matplotlib | Data visualization  |
| QR Code    | Attendance scanning |

## Project Structure
smart-attendance-portal
│
├── app.py
├── supabase_client.py
├── requirements.txt
│
├── pages
│   ├── admin_dashboard.py
│   ├── analytics_dashboard.py
│   └── defaulter_dashboard.py
│
└── README.md
```
## How to Run the Project

### 1 Install Dependencies

```
pip install -r requirements.txt
```

### 2 Run the Application

```
streamlit run app.py
```

The app will open in your browser:

```
http://localhost:8501
```

---

## System Architecture

```
Student Portal (Streamlit)
        ↓
Python Backend Logic
        ↓
Supabase Cloud Database
        ↓
Analytics & AI Dashboard
```

---

## Future Improvements

* Student login authentication
* Face recognition attendance
* Mobile app integration
* Real-time notifications
* Machine learning model for attendance prediction

---

## Author

**Pravin Kamble**
AI & ML Engineering Student

GitHub: https://github.com/Pravin-1403
