import streamlit as st
from pypdf import PdfReader
from database import create_table, save_student

create_table()

st.set_page_config(
    page_title="Career Placement Assistant",
    page_icon="🎓"
)

st.title("🎓 AI-Powered Career & Placement Assistant")

st.header("Student Registration")

name = st.text_input("Full Name")

email = st.text_input("Email Address")

college = st.text_input("College Name")

qualification = st.selectbox(
    "Qualification",
    ["B.Tech", "B.Sc", "B.Com", "MCA", "MBA", "Other"]
)

skills = st.text_input(
    "Technical Skills",
    placeholder="Python, SQL, Java, Excel"
)

cgpa = st.number_input(
    "Enter CGPA",
    min_value=0.0,
    max_value=10.0,
    value=0.0,
    step=0.1
)

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

if st.button("Submit Registration"):

    if not name.strip():
        st.error("Please enter your name.")

    elif not email.strip() or "@" not in email:
        st.error("Please enter a valid email address.")

    elif not college.strip():
        st.error("Please enter your college name.")

    elif not skills.strip():
        st.error("Please enter your technical skills.")

    elif uploaded_file is None:
        st.error("Please upload your resume.")

    else:

        skill_list = [
            s.strip().lower()
            for s in skills.split(",")
            if s.strip()
        ]

        resume_data = uploaded_file.getvalue()

        saved = save_student(
            name=name,
            skills=", ".join(skill_list),
            cgpa=cgpa,
            email=email,
            college=college,
            qualification=qualification,
            resume_name=uploaded_file.name,
            resume_data=resume_data
        )

        if saved:

            st.success("Registration Successful!")

            st.write("Welcome,", name)

            st.subheader("Career Recommendations")

            if "python" in skill_list and "sql" in skill_list:
                st.write("📊 Data Analyst")

            if "java" in skill_list:
                st.write("💻 Java Developer")

            if "excel" in skill_list:
                st.write("📈 Excel Executive")

            if "html" in skill_list and "css" in skill_list:
                st.write("🌐 Web Developer")

            if "machine learning" in skill_list:
                st.write("🤖 Machine Learning Engineer")

            try:
                reader = PdfReader(uploaded_file)

                resume_text = ""

                for page in reader.pages:
                    resume_text += page.extract_text() or ""

                available_skills = [
                    "python", "java", "sql",
                    "machine learning", "html",
                    "css", "excel"
                ]

                found_skills = [
                    skill for skill in available_skills
                    if skill in resume_text.lower()
                ]

                st.subheader("Resume Analysis")

                if found_skills:
                    for skill in found_skills:
                        st.write("✅", skill.title())
                else:
                    st.info("No matching skills found.")

            except Exception:
                st.warning("Resume saved, but PDF analysis failed.")

        else:
            st.warning("This student name is already registered.")

st.divider()

st.caption("AI-Powered Career & Placement Assistant")