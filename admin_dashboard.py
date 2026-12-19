
import streamlit as st
import sqlite3
import pandas as pd

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

try:
    st.set_page_config(page_title="Admin Dashboard", page_icon="📊", layout="wide")
except st.errors.StreamlitAPIException:
    # When opened through the main app, its page config is already set.
    pass

DB_NAME = "career_data.db"

def get_admin_credentials():
    """Read admin credentials from Streamlit secrets."""
    try:
        return st.secrets["admin"]["username"], st.secrets["admin"]["password"]
    except (KeyError, FileNotFoundError):
        return None, None


# --------------------------------
# DATABASE CONNECTION
# --------------------------------

def get_connection():
    return sqlite3.connect(DB_NAME)


# --------------------------------
# ADMIN LOGIN
# --------------------------------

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

        else:
            if not admin_username or not admin_password:
                st.error("Admin login is not configured. Add credentials to Streamlit secrets.")
            else:
                st.error("Invalid username or password.")

    st.stop()


# --------------------------------
# ADMIN DASHBOARD
# --------------------------------

st.success("Admin Login Successful!")

if st.button("Logout"):
    st.session_state.admin_logged_in = False
    st.rerun()


# --------------------------------
# GET STUDENT DETAILS
# --------------------------------

conn = get_connection()

students = pd.read_sql_query(
    """
    SELECT
        id,
        name,
        email,
        college,
        qualification,
        skills,
        cgpa,
        resume_name,
        resume_data
    FROM students
    ORDER BY id DESC
    """,
    conn
)


# --------------------------------
# GET LATEST STUDENT RESULTS
# --------------------------------

results = pd.read_sql_query(
    """
    SELECT
        r.student_id,
        r.resume_score,
        r.hr_score,
        r.mock_score,
        r.final_test_score,
        r.overall_score
    FROM student_results r
    INNER JOIN (
        SELECT student_id, MAX(id) AS latest_id
        FROM student_results
        GROUP BY student_id
    ) latest
    ON r.id = latest.latest_id
    """,
    conn
)

conn.close()


# --------------------------------
# TOTAL STUDENTS
# --------------------------------

total_students = len(students)

st.subheader("Student Statistics")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Registered Students",
        total_students
    )

with col2:
    st.metric(
        "Students With Results",
        results["student_id"].nunique()
        if not results.empty else 0
    )


st.divider()


# --------------------------------
# STUDENT DETAILS
# --------------------------------

st.subheader("👨‍🎓 Registered Students")

if not students.empty:

    display_data = students.drop(
        columns=["resume_data"]
    )

    st.dataframe(
        display_data,
        use_container_width=True
    )

else:
    st.info("No student records found.")


st.divider()


# --------------------------------
# RESUME DOWNLOAD
# --------------------------------

st.subheader("📄 Download Student Resumes")

if not students.empty:

    for _, student in students.iterrows():

        resume_data = student["resume_data"]
        resume_name = student["resume_name"]

        if (
            resume_data is not None
            and resume_name
        ):

            st.download_button(
                label=f"Download {student['name']}'s Resume",
                data=resume_data,
                file_name=resume_name,
                mime="application/pdf",
                key=f"resume_{student['id']}"
            )

        else:
            st.info(
                f"No resume available for {student['name']}"
            )


st.divider()


# --------------------------------
# STUDENT PERFORMANCE
# --------------------------------

st.subheader("📈 Student Performance Tracking")

if not results.empty:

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

st.caption(
    "AI-Powered Career & Placement Assistant"
)
