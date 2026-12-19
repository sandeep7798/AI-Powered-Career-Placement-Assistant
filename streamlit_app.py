import streamlit as st
from pypdf import PdfReader
from io import BytesIO

from database import (
    create_table,
    register_student,
    authenticate_student,
    get_student_by_id,
    get_student_resume,
    save_resume_analysis,
    get_resume_analysis
)

from job_matching import analyze_resume


# PAGE CONFIGURATION

st.set_page_config(
    page_title="Career Placement Assistant",
    page_icon="🎓",
    layout="wide"
)

create_table()

if "student" not in st.session_state:
    st.session_state.student = None

st.title("🎓 AI-Powered Career & Placement Assistant")


# STUDENT DASHBOARD

if st.session_state.student:

    student = get_student_by_id(st.session_state.student["id"])

    if student is None:
        st.session_state.student = None
        st.rerun()

    st.success(f"Welcome, {student['name']}!")

    st.page_link(
        "pages/1_Interview_Practice.py",
        label="Interview Practice & Skill Gap Analysis",
        icon="🎤"
    )

    col1, col2 = st.columns(2)

    col1.metric("Student ID", student["id"])
    col2.metric("CGPA", student["cgpa"])

    st.divider()

    # STUDENT PROFILE

    st.subheader("👤 Student Profile")
    st.write("Name:", student["name"])
    st.write("Email:", student["email"])
    st.write("College:", student["college"])
    st.write("Qualification:", student["qualification"])

    st.subheader("🧠 Your Skills")
    st.write(student["skills"])

    st.divider()

    # RESUME ANALYSIS

    st.subheader("📄 Resume Analysis")

    if st.button("🔄 Re-analyze My Resume"):

        resume = get_student_resume(student["id"])

        if not resume or not resume.get("resume_data"):
            st.warning("No resume found in your account.")

        else:
            try:
                reader = PdfReader(BytesIO(resume["resume_data"]))

                resume_text = ""

                for page in reader.pages:
                    resume_text += page.extract_text() or ""

                if not resume_text.strip():
                    st.error("Could not extract text from this PDF.")

                else:
                    result = analyze_resume(
                        resume_text,
                        student["skills"]
                    )

                    save_resume_analysis(
                        student_id=student["id"],
                        resume_name=resume["resume_name"],
                        extracted_skills=result["extracted_skills"],
                        qualification_summary=student["qualification"],
                        recommended_jobs=result["recommendations"],
                        job_matches=result["job_matches"]
                    )

                    st.success("Resume analysis updated successfully!")
                    st.rerun()

            except Exception as e:
                st.error(f"Resume analysis failed: {e}")

    st.divider()

    # DISPLAY SAVED ANALYSIS

    analysis = get_resume_analysis(student["id"])

    if analysis:

        st.write("Resume:", analysis["resume_name"])

        st.write("Extracted Skills:")

        for skill in analysis["extracted_skills"]:
            st.write("✅", skill.title())

        st.subheader("💼 Recommended Job Roles")

        recommendations = analysis["recommended_jobs"]

        if recommendations:

            for item in recommendations:
                st.write(f"**{item['job_role']}**")

                percentage = int(item["match_percentage"])
                st.progress(max(0, min(100, percentage)))

                st.write(f"Match: {percentage}%")

        else:
            st.info("No matching job roles found.")

        st.divider()

        st.subheader("📊 Detailed Job Matching")

        for role, details in analysis["job_matches"].items():

            with st.expander(role):

                st.write(
                    f"Match Percentage: {details['match_percentage']}%"
                )

                st.write("✅ Matching Skills")

                if details["matching_skills"]:
                    st.write(", ".join(details["matching_skills"]))
                else:
                    st.write("No matching skills.")

                st.write("❌ Missing Skills")

                if details["missing_skills"]:
                    st.write(", ".join(details["missing_skills"]))
                else:
                    st.write("No missing skills.")

        st.info("Analysis is saved in your student account.")

    else:
        st.warning(
            "Resume analysis is not available yet. "
            "Click Re-analyze My Resume above."
        )

    # LOGOUT

    if st.button("Logout"):
        st.session_state.student = None
        st.rerun()


# STUDENT REGISTRATION AND LOGIN

else:

    register_tab, login_tab = st.tabs(
        ["📝 Student Registration", "🔐 Student Login"]
    )

    # REGISTRATION

    with register_tab:

        st.header("Student Registration")

        with st.form("registration_form"):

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

            password = st.text_input(
                "Create Password",
                type="password"
            )

            confirm_password = st.text_input(
                "Confirm Password",
                type="password"
            )

            uploaded_file = st.file_uploader(
                "Upload Resume (PDF)",
                type=["pdf"]
            )

            submitted = st.form_submit_button("Create Account")

        if submitted:

            if not name.strip():
                st.error("Enter your full name.")

            elif not email.strip() or "@" not in email:
                st.error("Enter a valid email address.")

            elif not college.strip():
                st.error("Enter your college name.")

            elif not skills.strip():
                st.error("Enter your technical skills.")

            elif len(password) < 8:
                st.error("Password must contain at least 8 characters.")

            elif password != confirm_password:
                st.error("Passwords do not match.")

            elif uploaded_file is None:
                st.error("Please upload your resume.")

            else:

                try:
                    resume_data = uploaded_file.getvalue()

                    reader = PdfReader(BytesIO(resume_data))

                    resume_text = ""

                    for page in reader.pages:
                        resume_text += page.extract_text() or ""

                    if not resume_text.strip():

                        st.error(
                            "Could not extract text from this PDF. "
                            "Please upload a text-based PDF resume."
                        )

                    else:

                        result = analyze_resume(resume_text, skills)

                        final_skills = result["all_skills"]

                        saved = register_student(
                            name=name,
                            email=email,
                            college=college,
                            qualification=qualification,
                            skills=", ".join(final_skills),
                            cgpa=cgpa,
                            password=password,
                            resume_name=uploaded_file.name,
                            resume_data=resume_data
                        )

                        if saved:

                            new_student = authenticate_student(
                                email,
                                password
                            )

                            if new_student:

                                save_resume_analysis(
                                    student_id=new_student["id"],
                                    resume_name=uploaded_file.name,
                                    extracted_skills=result["extracted_skills"],
                                    qualification_summary=qualification,
                                    recommended_jobs=result["recommendations"],
                                    job_matches=result["job_matches"]
                                )

                                st.success(
                                    "Registration successful! "
                                    "Your resume has been analyzed."
                                )

                                st.write("Extracted Skills:")

                                st.write(
                                    ", ".join(result["extracted_skills"])
                                )

                                st.subheader("💼 Recommended Job Roles")

                                for item in result["recommendations"]:
                                    st.write(
                                        f"{item['job_role']} - "
                                        f"{item['match_percentage']}%"
                                    )

                                st.info(
                                    "Please log in to view your complete analysis."
                                )

                            else:
                                st.error(
                                    "Account created, but login could not be completed."
                                )

                        else:
                            st.error("This email is already registered.")

                except Exception as e:
                    st.error(f"Registration failed: {e}")

    # LOGIN

    with login_tab:

        st.header("Student Login")

        with st.form("login_form"):

            login_email = st.text_input("Email Address")

            login_password = st.text_input(
                "Password",
                type="password"
            )

            login_button = st.form_submit_button("Login")

        if login_button:

            student = authenticate_student(
                login_email,
                login_password
            )

            if student:
                st.session_state.student = student
                st.success("Login successful!")
                st.rerun()

            else:
                st.error("Invalid email or password.")


# FOOTER

st.divider()
st.caption("AI-Powered Career & Placement Assistant")