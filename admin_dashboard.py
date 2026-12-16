import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(
    page_title="Admin Dashboard",
    page_icon="📊"
)

st.title("📊 Admin Dashboard")
st.header("Career Placement Assistant")

# Connect database
conn = sqlite3.connect("career_data.db")

# Get student records
students = pd.read_sql_query(
    """
    SELECT id, name, email, college,
           qualification, skills, cgpa,
           resume_name, resume_data
    FROM students
    """,
    conn
)

conn.close()

# Total students
st.metric(
    "Total Registered Students",
    len(students)
)

st.divider()

st.subheader("Student Details")

if not students.empty:

    display_data = students.drop(
        columns=["resume_data"]
    )

    st.dataframe(
        display_data,
        use_container_width=True
    )

    st.divider()

    st.subheader("Download Student Resumes")

    for index, student in students.iterrows():

        resume_data = student["resume_data"]
        resume_name = student["resume_name"]

        if resume_data is not None and resume_name:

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

else:

    st.info("No student records found.")

st.caption("AI-Powered Career & Placement Assistant")