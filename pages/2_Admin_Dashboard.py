import streamlit as st
import pandas as pd

# Import existing Admin Dashboard
from admin_dashboard import *  # noqa: F401,F403

# Import database function
from database import get_all_interview_results


# --------------------------------
# INTERVIEW PRACTICE RESULTS
# --------------------------------

st.divider()

st.subheader("🎤 Interview Practice Results")

interview_results = get_all_interview_results()

if interview_results:

    interview_df = pd.DataFrame(interview_results)

    interview_df = interview_df[
        [
            "id",
            "student_id",
            "name",
            "email",
            "job_role",
            "category",
            "total_score",
            "created_at"
        ]
    ]

    interview_df.columns = [
        "Result ID",
        "Student ID",
        "Student Name",
        "Email",
        "Job Role",
        "Interview Category",
        "Total Score (/125)",
        "Date"
    ]

    st.metric(
        "Total Interview Attempts",
        len(interview_df)
    )

    st.dataframe(
        interview_df,
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No interview results available yet.")