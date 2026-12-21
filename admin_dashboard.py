
import streamlit as st
import pandas as pd

from database import (
    get_all_students,
    get_latest_student_results,
    get_all_interview_results,
    get_student_interview_results
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Admin Dashboard",
    page_icon="📊",
    layout="wide"
)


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


st.title("AI-Powered Career & Placement Assistant")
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
            st.error("Admin login is not configured. Check Streamlit Secrets.")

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
# FETCH DATABASE DATA
# ==========================================

try:
    students = pd.DataFrame(get_all_students())

    assessment_results = pd.DataFrame(
        get_latest_student_results()
    )

    interview_results = pd.DataFrame(
        get_all_interview_results()
    )

except Exception as error:
    st.error("Unable to load dashboard data.")
    st.exception(error)
    st.stop()


# ==========================================
# STATISTICS
# ==========================================

st.subheader("Overall Statistics")

total_students = len(students)

total_interviews = len(interview_results)

students_attempted = (
    interview_results["student_id"].nunique()
    if not interview_results.empty
    else 0
)

students_not_attempted = max(
    total_students - students_attempted,
    0
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Registered Students", total_students)
col2.metric("Interviews Submitted", total_interviews)
col3.metric("Students Attended", students_attempted)
col4.metric("Not Attended", students_not_attempted)

st.divider()


# ==========================================
# REGISTERED STUDENTS
# ==========================================

st.subheader("1. All Registered Students")

if not students.empty:

    display_students = students.drop(
        columns=["resume_data"],
        errors="ignore"
    )

    st.dataframe(
        display_students,
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No registered students found.")


st.divider()


# ==========================================
# STUDENTS WHO ATTENDED / NOT ATTENDED
# ==========================================

st.subheader("2. Interview Attendance")

if not students.empty and "id" in students.columns:

    attempted_ids = (
        set(interview_results["student_id"].tolist())
        if not interview_results.empty
        else set()
    )

    attendance = students.copy()

    attendance["Interview Status"] = attendance["id"].apply(
        lambda student_id:
        "Completed" if student_id in attempted_ids
        else "Not Attended"
    )

    attendance = attendance.drop(
        columns=["resume_data"],
        errors="ignore"
    )

    st.dataframe(
        attendance,
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No student attendance information available.")


st.divider()


# ==========================================
# INTERVIEW RESULTS
# ==========================================

st.subheader("3. All Interview Results")

if not interview_results.empty:

    st.dataframe(
        interview_results[
            [
                "student_id",
                "name",
                "email",
                "job_role",
                "category",
                "total_score",
                "created_at"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No interview submissions found yet.")


st.divider()


# ==========================================
# INDIVIDUAL STUDENT INTERVIEW DETAILS
# ==========================================

st.subheader("4. Individual Student Interview Details")

if not students.empty and not interview_results.empty:

    student_options = {
        f"{row['name']} ({row['email']}) - ID: {row['id']}":
        row["id"]
        for _, row in students.iterrows()
    }

    selected_student = st.selectbox(
        "Select Student",
        options=list(student_options.keys())
    )

    student_id = student_options[selected_student]

    try:

        student_history = get_student_interview_results(
            student_id
        )

        if student_history:

            st.success(
                f"Found {len(student_history)} interview submission(s)."
            )

            for index, interview in enumerate(student_history, 1):

                title = (
                    f"Interview {index} | "
                    f"{interview.get('job_role', 'Unknown Role')} | "
                    f"Score: {interview.get('total_score', 0)}"
                )

                with st.expander(title):

                    st.write(
                        "**Category:**",
                        interview.get("category", "N/A")
                    )

                    st.write(
                        "**Interview Date:**",
                        str(interview.get("created_at", "N/A"))
                    )

                    st.metric(
                        "Total Score",
                        interview.get("total_score", 0)
                    )

                    questions = interview.get("questions", [])
                    answers = interview.get("answers", [])
                    scores = interview.get("individual_scores", [])
                    feedback = interview.get("feedback", [])

                    st.markdown("### Questions and Answers")

                    if questions:

                        for q_index, question in enumerate(questions):

                            st.markdown(
                                f"**Question {q_index + 1}:** {question}"
                            )

                            answer = (
                                answers[q_index]
                                if q_index < len(answers)
                                else "No answer"
                            )

                            st.write("**Student Answer:**")
                            st.write(answer)

                            if q_index < len(scores):
                                st.write("**Score:**")
                                st.json(scores[q_index])

                            if q_index < len(feedback):
                                st.write("**Feedback:**")
                                st.json(feedback[q_index])

                            st.divider()

                    else:
                        st.info("Question details are not available.")

        else:
            st.info("This student has no interview submissions.")

    except Exception as error:
        st.error("Unable to load individual interview details.")
        st.exception(error)

else:
    st.info("Interview details will appear after students submit interviews.")


st.divider()


# ==========================================
# RESUME DOWNLOADS
# ==========================================

st.subheader("5. Download Student Resumes")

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
    st.info("No student resumes available.")


st.divider()


# ==========================================
# ASSESSMENT PERFORMANCE
# ==========================================

st.subheader("6. Student Assessment Performance")

if not assessment_results.empty and not students.empty:

    performance = assessment_results.merge(
        students[["id", "name", "email"]],
        left_on="student_id",
        right_on="id",
        how="left"
    )

    available_columns = [
        column for column in [
            "name",
            "email",
            "resume_score",
            "hr_score",
            "mock_score",
            "final_test_score",
            "overall_score"
        ]
        if column in performance.columns
    ]

    st.dataframe(
        performance[available_columns],
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No assessment results available yet.")


st.divider()

st.caption("AI-Powered Career & Placement Assistant | Admin Panel")
