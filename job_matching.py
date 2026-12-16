import streamlit as st

def match_job(resume_skills, job_role):

    job_requirements = {

        "Data Analyst": [
            "python", "sql", "excel", "power bi"
        ],

        "Python Developer": [
            "python", "sql", "django", "flask"
        ],

        "Machine Learning Engineer": [
            "python", "machine learning",
            "pandas", "numpy", "scikit-learn"
        ],

        "Web Developer": [
            "html", "css", "javascript", "python"
        ]
    }

    required = job_requirements[job_role]

    matching = [
        skill for skill in required
        if skill in resume_skills
    ]

    missing = [
        skill for skill in required
        if skill not in resume_skills
    ]

    percentage = (len(matching) / len(required)) * 100

    return matching, missing, percentage


st.title("💼 Resume vs Job Matching")

job_role = st.selectbox(
    "Select Job Role",
    [
        "Data Analyst",
        "Python Developer",
        "Machine Learning Engineer",
        "Web Developer"
    ]
)

skills_input = st.text_input(
    "Enter Resume Skills",
    placeholder="Python, SQL, Excel"
)

if st.button("Analyze Job Match"):

    if skills_input.strip():

        resume_skills = [
            skill.strip().lower()
            for skill in skills_input.split(",")
        ]

        matching, missing, percentage = match_job(
            resume_skills,
            job_role
        )

        st.subheader("Job Matching Results")

        st.metric(
            "Resume Match Percentage",
            f"{percentage:.2f}%"
        )

        st.write("✅ Matching Skills")

        for skill in matching:
            st.write(skill.title())

        st.write("❌ Missing Skills")

        for skill in missing:
            st.write(skill.title())

        st.success("Job matching completed!")

    else:
        st.warning("Please enter your resume skills.")