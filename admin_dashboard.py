
import streamlit as st
import pandas as pd

from database import (
    get_all_students,
    get_latest_student_results
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

try:
    st.set_page_config(
        page_title="Admin Dashboard",
        page_icon="📊",
        layout="wide"
    )
except st.errors.StreamlitAPIException:
    pass


# ==========================================
# ADMIN CREDENTIALS
# ==========================================

def get_admin_credentials():
    try:
        return (
            st.secrets["admin"]["username"],
            st.secrets["admin"]["password"]
        )
    except (KeyError, FileNotFoundError):
        return None, None


# ==========================================
# ADMIN LOGIN
# ==========================================

if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False

st.title("📊 AI-Powered Career & Placement Assistant")
st.header("Admin Dashboard")

if not st.session_state.admin_logged_in:

    st.subheader("Admin Login")

    username = st.text_input("Admin Username")

    password = st.text_input(
        "Admin Password",
        type="password"
    )

    if st.button("Login"):

        admin_username, admin_password = get_admin_credentials()

        if (
            admin_username
            and admin_password
            and username == admin_username
            and password == admin_password
        ):
            st.session_state.admin_logged_in = True
            st.rerun()

        elif not admin_username or not admin_password:
            st.error(
                "Admin login is not configured. "
                "Check Streamlit secrets."
            )

        else:
            st.error("Invalid username or password.")

    st.stop()


# ==========================================
# ADMIN DASHBOARD
# ==========================================

st.success("Admin Login Successful!")

if st.button("Logout"):
    st.session_state.admin_logged_in = False
    st.rerun()


# ==========================================
# FETCH DATABASE RECORDS
# ==========================================

try:
    students = pd.DataFrame(get_all_students())

    results = pd.DataFrame(get_latest_student_results())

except Exception as error:
    st.error("Unable to load dashboard data.")
    st.exception(error)
    st.stop()


# ==========================================
# STUDENT STATISTICS
# ==========================================

st.subheader("Student Statistics")

total_students = len(students)

students_with_results = (
    results["student_id"].nunique()
    if not results.empty and "student_id" in results.columns
    else 0
)

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Registered Students",
        total_students
    )

with col2:
    st.metric(
        "Students With Results",
        students_with_results
    )

st.divider()


# ==========================================
# REGISTERED STUDENTS
# ==========================================

st.subheader("👨‍🎓 Registered Students")

if not students.empty:

    display_data = students.drop(
        columns=["resume_data"],
        errors="ignore"
    )

    st.dataframe(
        display_data,
        use_container_width=True
    )

else:
    st.info("No student records found.")

st.divider()


# ==========================================
# RESUME DOWNLOAD
# ==========================================

st.subheader("📄 Download Student Resumes")

if not students.empty:

    for _, student in students.iterrows():

        resume_data = student.get("resume_data")
        resume_name = student.get("resume_name")

        if resume_data is not None and resume_name:

            st.download_button(
                label=f"Download {student['name']}'s Resume",
                data=resume_data,
                file_name=resume_name,
                mime="application/pdf",
                key=f"resume_{student['id']}"
            )

else:
    st.info("No student records available.")


st.divider()


# ==========================================
# STUDENT PERFORMANCE
# ==========================================

st.subheader("📈 Student Performance Tracking")

if not results.empty and not students.empty:

    performance = results.merge(
        students[["id", "name", "email"]],
        left_on="student_id",
        right_on="id",
        how="left"
    )

    performance = performance[
        [
            "name",
            "email",
            "resume_score",
            "hr_score",
            "mock_score",
            "final_test_score",
            "overall_score"
        ]
    ]

    performance.columns = [
        "Student Name",
        "Email",
        "Resume Score",
        "HR Score",
        "Mock Interview Score",
        "Final Test Score",
        "Overall Score"
    ]

    st.dataframe(
        performance,
        use_container_width=True
    )

else:
    st.info(
        "No assessment results available yet. "
        "Results will appear after students complete assessments."
    )


st.divider()

st.caption("AI-Powered Career & Placement Assistant")
