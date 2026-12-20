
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

from job_matching import (
    analyze_resume,
    extract_skills,
    analyze_skill_gap
)


# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Career Placement Assistant",
    page_icon="🎓",
    layout="wide"
)

create_table()

if "student" not in st.session_state:
    st.session_state.student = None

if "job_match_result" not in st.session_state:
    st.session_state.job_match_result = None

if "job_match_student_id" not in st.session_state:
    st.session_state.job_match_student_id = None

st.title("🎓 AI-Powered Career & Placement Assistant")


# ==========================================================
# 2. PDF TEXT EXTRACTION
# ==========================================================

def extract_resume_text(resume_data):

    reader = PdfReader(BytesIO(resume_data))

    resume_text = ""

    for page in reader.pages:
        resume_text += page.extract_text() or ""

    return resume_text


# ==========================================================
# 3. RESUME-TO-JOB DESCRIPTION MATCHING
# ==========================================================

def compare_resume_with_job_description(
    resume_result,
    job_description
):

    required_skills = extract_skills(job_description)

    # Include profile skills and resume skills

    profile_skills = resume_result.get(
        "all_skills", []
    )

    extracted_skills = resume_result.get(
        "extracted_skills", []
    )

    project_skills = resume_result.get(
        "projects", {}
    ).get("project_skills", [])

    all_resume_skills = list(dict.fromkeys(

        [
            str(skill).strip().lower()
            for skill in (
                profile_skills
                + extracted_skills
                + project_skills
            )
            if str(skill).strip()
        ]

    ))

    matching_skills = [
        skill for skill in required_skills
        if skill in all_resume_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in all_resume_skills
    ]

    if required_skills:

        match_percentage = (
            len(matching_skills) / len(required_skills)
        ) * 100

    else:

        match_percentage = 0

    return {

        "required_skills": required_skills,

        "matching_skills": matching_skills,

        "missing_skills": missing_skills,

        "match_percentage": round(
            match_percentage, 2
        )
    }


# ==========================================================
# 4. DISPLAY SKILL GAP ANALYSIS
# ==========================================================

def display_skill_gap_analysis(result):

    st.divider()

    st.header(
        "🎯 Skill Gap Identification & Improvement Suggestions"
    )

    st.write(
        "Select a job role to identify your missing skills "
        "and receive suggestions for improving your skills."
    )

    skill_gap_data = result.get(
        "skill_gap_analysis", {}
    )

    if not skill_gap_data:

        st.warning(
            "Skill gap analysis is not available."
        )

        return

    available_roles = list(skill_gap_data.keys())

    recommendations = result.get(
        "recommendations", []
    )

    recommended_roles = [
        item["job_role"]
        for item in recommendations
        if item.get("job_role") in skill_gap_data
    ]

    # Show recommended roles first

    role_options = list(dict.fromkeys(
        recommended_roles + available_roles
    ))

    selected_role = st.selectbox(
        "Select Your Target Job Role",
        role_options,
        key="skill_gap_selected_role"
    )

    gap = skill_gap_data.get(selected_role)

    if not gap:

        st.info(
            "Skill gap information is unavailable for this role."
        )

        return

    st.divider()

    st.subheader(
        f"📊 Skill Gap Report: {selected_role}"
    )

    # SCORE METRICS

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Required Skills",
        gap.get("total_required_skills", 0)
    )

    col2.metric(
        "Matching Skills",
        gap.get("total_matching_skills", 0)
    )

    col3.metric(
        "Missing Skills",
        gap.get("total_missing_skills", 0)
    )

    col4.metric(
        "Skill Match",
        f"{gap.get('skill_match_percentage', 0)}%"
    )

    # MATCH PERCENTAGE

    st.write("**Skill Match Percentage**")

    match_percentage = gap.get(
        "skill_match_percentage", 0
    )

    st.progress(
        max(0, min(100, int(match_percentage)))
    )

    st.write(
        f"{match_percentage}%"
    )

    # SKILL GAP PERCENTAGE

    st.write("**Skill Gap Percentage**")

    gap_percentage = gap.get(
        "skill_gap_percentage", 0
    )

    st.progress(
        max(0, min(100, int(gap_percentage)))
    )

    st.write(
        f"{gap_percentage}%"
    )

    st.divider()

    # MATCHING AND MISSING SKILLS

    matching_col, missing_col = st.columns(2)

    with matching_col:

        st.subheader("✅ Matching Skills")

        matching_skills = gap.get(
            "matching_skills", []
        )

        if matching_skills:

            for skill in matching_skills:

                st.success(
                    skill.title()
                )

        else:

            st.info(
                "No matching skills found."
            )

    with missing_col:

        st.subheader("❌ Missing Skills")

        missing_skills = gap.get(
            "missing_skills", []
        )

        if missing_skills:

            for skill in missing_skills:

                st.warning(
                    skill.title()
                )

        else:

            st.success(
                "Excellent! All required skills are available."
            )

    st.divider()

    # IMPROVEMENT SUGGESTIONS

    st.subheader(
        "📚 Skill Improvement Suggestions"
    )

    suggestions = gap.get(
        "improvement_suggestions", []
    )

    if suggestions:

        for index, item in enumerate(suggestions, start=1):

            skill = item.get(
                "skill", "Unknown"
            )

            priority = item.get(
                "priority", "Medium"
            )

            suggestion = item.get(
                "suggestion",
                "Practise this skill with a small project."
            )

            with st.expander(
                f"{index}. {skill.title()} - {priority} Priority"
            ):

                if priority == "High":

                    st.error(
                        f"Priority: {priority}"
                    )

                else:

                    st.info(
                        f"Priority: {priority}"
                    )

                st.write(
                    "**What should you learn?**"
                )

                st.write(suggestion)

    else:

        st.success(
            "No skill gaps found. You have all the required skills "
            "for this selected role."
        )

    st.divider()

    # LEARNING ROADMAP

    st.subheader(
        "🗺️ Your Learning Roadmap"
    )

    roadmap = gap.get(
        "learning_roadmap", []
    )

    if roadmap:

        st.write(
            "Follow this order to improve your missing skills:"
        )

        for index, skill in enumerate(roadmap, start=1):

            st.write(
                f"**Step {index}:** Learn {skill.title()}"
            )

        st.info(
            "Complete the skills one by one and practise each "
            "through small projects."
        )

    else:

        st.success(
            "Your learning roadmap is complete for this role!"
        )


# ==========================================================
# 5. DISPLAY ADVANCED RESUME ANALYSIS
# ==========================================================

def display_advanced_analysis(result):

    st.divider()
    st.header("📊 Advanced Resume Analysis")

    # ATS SCORE

    ats = result.get("ats_details", {})

    ats_score = ats.get("ats_score", 0)

    st.subheader("🎯 ATS Compatibility Score")

    score_col1, score_col2 = st.columns([1, 2])

    with score_col1:

        st.metric(
            "ATS Score",
            f"{ats_score}/100"
        )

    with score_col2:

        st.progress(
            max(0, min(100, int(ats_score)))
        )

        if ats_score >= 75:
            st.success("Good resume compatibility.")

        elif ats_score >= 50:
            st.warning("Your resume can be improved.")

        else:
            st.info("More improvements are recommended.")

    # ATS BREAKDOWN

    st.subheader("ATS Score Breakdown")

    breakdown = [
        ("Skills", "skill_score", 25),
        ("Projects", "project_score", 25),
        ("Keywords", "keyword_score", 20),
        ("Experience", "experience_score", 15),
        ("Resume Structure", "structure_score", 15)
    ]

    for label, key, maximum in breakdown:

        value = ats.get(key, 0)

        st.write(
            f"**{label}:** {value}/{maximum}"
        )

        st.progress(
            max(
                0,
                min(
                    100,
                    int(value / maximum * 100)
                )
            )
        )

    # PROJECT ANALYSIS

    st.divider()
    st.subheader("🚀 Project Analysis")

    projects = result.get("projects", {})

    project_titles = projects.get(
        "project_titles", []
    )

    project_skills = projects.get(
        "project_skills", []
    )

    st.metric(
        "Projects Detected",
        projects.get("project_count", 0)
    )

    if project_titles:

        st.write("**Detected Project Titles:**")

        for title in project_titles:
            st.write("✅", title)

    else:

        st.info("No project titles detected.")

    st.write("**Project-related Skills:**")

    if project_skills:

        st.write(
            ", ".join(
                skill.title()
                for skill in project_skills
            )
        )

    else:

        st.info("No project-related skills detected.")

    # KEYWORD ANALYSIS

    st.divider()
    st.subheader("🔑 Resume Keyword Analysis")

    keywords = result.get("keywords", {})

    found_keywords = keywords.get(
        "found_keywords", []
    )

    missing_keywords = keywords.get(
        "missing_keywords", []
    )

    keyword_col1, keyword_col2 = st.columns(2)

    with keyword_col1:

        st.success("✅ Found Keywords")

        if found_keywords:

            for keyword in found_keywords:
                st.write("•", keyword.title())

        else:

            st.write("No keywords detected.")

    with keyword_col2:

        st.warning("⚠️ Missing Keywords")

        if missing_keywords:

            for keyword in missing_keywords:
                st.write("•", keyword.title())

        else:

            st.write("No missing keywords.")

    # RESUME SECTION ANALYSIS

    st.divider()
    st.subheader("📄 Resume Section Analysis")

    sections = result.get("sections", {})

    if sections:

        for section, available in sections.items():

            if available:
                st.write(f"✅ {section}")

            else:
                st.write(f"❌ {section} - Missing")

    else:

        st.info(
            "Resume section information is unavailable."
        )

    # EXPERIENCE ANALYSIS

    st.divider()
    st.subheader("💼 Experience Analysis")

    experience = result.get("experience", {})

    if experience:

        st.write(
            "**Experience Type:**",
            experience.get("experience_type", "Not available")
        )

        st.write(
            "**Has Professional Experience:**",
            experience.get("has_experience", False)
        )

        st.write(
            "**Experience Indicators:**",
            ", ".join(
                experience.get(
                    "experience_indicators", []
                )
            ) or "None"
        )

    else:

        st.info(
            "Experience information is unavailable."
        )

    # JOB RECOMMENDATIONS

    st.divider()
    st.subheader("🎯 Recommended Job Roles")

    recommendations = result.get(
        "recommendations", []
    )

    if recommendations:

        for item in recommendations:

            role = item.get(
                "job_role", "Unknown Role"
            )

            percentage = item.get(
                "match_percentage", 0
            )

            st.write(f"**{role}**")

            st.progress(
                max(
                    0,
                    min(100, int(percentage))
                )
            )

            st.write(
                f"Match Percentage: {percentage}%"
            )

    else:

        st.info("No matching job roles found.")

    # DETAILED JOB MATCHING

    st.divider()
    st.subheader("📌 Detailed Job Matching")

    job_matches = result.get(
        "job_matches", {}
    )

    if job_matches:

        for role, details in job_matches.items():

            with st.expander(role):

                st.write(
                    f"**Match Percentage:** "
                    f"{details.get('match_percentage', 0)}%"
                )

                st.write("✅ Matching Skills")

                matching = details.get(
                    "matching_skills", []
                )

                st.write(
                    ", ".join(matching)
                    if matching
                    else "No matching skills."
                )

                st.write("❌ Missing Skills")

                missing = details.get(
                    "missing_skills", []
                )

                st.write(
                    ", ".join(missing)
                    if missing
                    else "No missing skills."
                )

                st.write("🔑 Matching Keywords")

                matching_keywords = details.get(
                    "matching_keywords", []
                )

                st.write(
                    ", ".join(matching_keywords)
                    if matching_keywords
                    else "No matching keywords."
                )

    else:

        st.info(
            "Detailed job matching is unavailable."
        )

    st.caption(
        "Note: ATS score and job matches are rule-based "
        "estimates, not scores from an actual employer ATS platform."
    )


# ==========================================================
# 6. DISPLAY JOB DESCRIPTION MATCHING
# ==========================================================

def display_job_description_matching(
    result,
    student_id
):

    st.divider()

    st.header("🏢 Resume-to-Job Description Matching")

    st.write(
        "Paste a company job description below to compare "
        "its required skills with your resume."
    )

    with st.form("job_description_form"):

        job_description = st.text_area(
            "Paste Job Description",
            height=220,
            placeholder=(
                "Example:\n"
                "We are looking for a Python Developer.\n"
                "Required skills: Python, SQL, Flask, Git, "
                "Machine Learning and API development."
            )
        )

        submitted = st.form_submit_button(
            "🔍 Analyse Job Match"
        )

    if submitted:

        if not job_description.strip():

            st.warning(
                "Please paste a job description first."
            )

        else:

            job_result = compare_resume_with_job_description(
                result,
                job_description
            )

            if not job_result["required_skills"]:

                st.warning(
                    "No supported technical skills were detected "
                    "in this job description. Please provide a "
                    "description containing specific skills."
                )

                st.session_state.job_match_result = None

            else:

                st.session_state.job_match_result = job_result

                st.session_state.job_match_student_id = student_id

    # DISPLAY RESULT

    job_result = st.session_state.job_match_result

    if (
        job_result
        and st.session_state.job_match_student_id == student_id
    ):

        st.divider()

        st.subheader("📊 Job Matching Results")

        percentage = job_result["match_percentage"]

        st.metric(
            "Resume–Job Match",
            f"{percentage}%"
        )

        st.progress(
            max(0, min(100, int(percentage)))
        )

        if percentage >= 75:

            st.success(
                "Your resume matches many of the detected job requirements."
            )

        elif percentage >= 50:

            st.warning(
                "Your resume has a moderate skill match. "
                "Review the missing skills."
            )

        else:

            st.info(
                "Your resume has a lower skill match. "
                "Review the required skills and learning areas."
            )

        st.write(
            "**Required Skills Detected:**",
            ", ".join(
                skill.title()
                for skill in job_result["required_skills"]
            )
        )

        col1, col2 = st.columns(2)

        with col1:

            st.success("✅ Matching Skills")

            if job_result["matching_skills"]:

                for skill in job_result["matching_skills"]:
                    st.write("•", skill.title())

            else:

                st.write("No matching skills.")

        with col2:

            st.warning("⚠️ Missing Skills")

            if job_result["missing_skills"]:

                for skill in job_result["missing_skills"]:
                    st.write("•", skill.title())

            else:

                st.write(
                    "All detected required skills are present."
                )

        st.caption(
            "This comparison uses supported skill patterns. "
            "It does not evaluate all job-description requirements "
            "or guarantee selection by an employer."
        )


# ==========================================================
# 7. STUDENT DASHBOARD
# ==========================================================

if st.session_state.student:

    student = get_student_by_id(
        st.session_state.student["id"]
    )

    if student is None:

        st.session_state.student = None
        st.session_state.job_match_result = None
        st.rerun()

    st.success(
        f"Welcome, {student['name']}!"
    )

    st.page_link(
        "pages/1_Interview_Practice.py",
        label="Interview Practice & Skill Gap Analysis",
        icon="🎤"
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Student ID",
        student["id"]
    )

    col2.metric(
        "CGPA",
        student["cgpa"]
    )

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

    resume = get_student_resume(
        student["id"]
    )

    if not resume or not resume.get("resume_data"):

        st.warning(
            "No resume found in your account."
        )

    else:

        st.write(
            "Resume:",
            resume["resume_name"]
        )

        try:

            resume_text = extract_resume_text(
                resume["resume_data"]
            )

            if not resume_text.strip():

                st.error(
                    "Could not extract text from this PDF. "
                    "Please upload a text-based PDF."
                )

            else:

                result = analyze_resume(
                    resume_text,
                    student["skills"]
                )

                if st.button(
                    "🔄 Re-analyze My Resume"
                ):

                    save_resume_analysis(
                        student_id=student["id"],
                        resume_name=resume["resume_name"],
                        extracted_skills=result["extracted_skills"],
                        qualification_summary=student["qualification"],
                        recommended_jobs=result["recommendations"],
                        job_matches=result["job_matches"]
                    )

                    st.success(
                        "Resume analysis updated successfully!"
                    )

                    st.rerun()

                # EXTRACTED SKILLS

                st.subheader(
                    "🧠 Extracted Resume Skills"
                )

                extracted_skills = result.get(
                    "extracted_skills", []
                )

                if extracted_skills:

                    for skill in extracted_skills:
                        st.write("✅", skill.title())

                else:

                    st.info(
                        "No skills detected."
                    )

                # ADVANCED ANALYSIS

                display_advanced_analysis(result)

                # NEW FEATURE: SKILL GAP ANALYSIS

                display_skill_gap_analysis(result)

                # JOB DESCRIPTION MATCHING

                display_job_description_matching(
                    result,
                    student["id"]
                )

                st.info(
                    "Your resume analysis is calculated "
                    "from your uploaded PDF and registered skills."
                )

        except Exception as e:

            st.error(
                f"Resume analysis failed: {e}"
            )

    # LOGOUT

    st.divider()

    if st.button("Logout"):

        st.session_state.student = None

        st.session_state.job_match_result = None

        st.session_state.job_match_student_id = None

        st.rerun()


# ==========================================================
# 8. STUDENT REGISTRATION AND LOGIN
# ==========================================================

else:

    register_tab, login_tab = st.tabs(
        [
            "📝 Student Registration",
            "🔐 Student Login"
        ]
    )

    # REGISTRATION

    with register_tab:

        st.header("Student Registration")

        with st.form("registration_form"):

            name = st.text_input(
                "Full Name"
            )

            email = st.text_input(
                "Email Address"
            )

            college = st.text_input(
                "College Name"
            )

            qualification = st.selectbox(
                "Qualification",
                [
                    "B.Tech",
                    "B.Sc",
                    "B.Com",
                    "MCA",
                    "MBA",
                    "Other"
                ]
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

            submitted = st.form_submit_button(
                "Create Account"
            )

        if submitted:

            if not name.strip():

                st.error(
                    "Enter your full name."
                )

            elif not email.strip() or "@" not in email:

                st.error(
                    "Enter a valid email address."
                )

            elif not college.strip():

                st.error(
                    "Enter your college name."
                )

            elif not skills.strip():

                st.error(
                    "Enter your technical skills."
                )

            elif len(password) < 8:

                st.error(
                    "Password must contain at least 8 characters."
                )

            elif password != confirm_password:

                st.error(
                    "Passwords do not match."
                )

            elif uploaded_file is None:

                st.error(
                    "Please upload your resume."
                )

            else:

                try:

                    resume_data = uploaded_file.getvalue()

                    resume_text = extract_resume_text(
                        resume_data
                    )

                    if not resume_text.strip():

                        st.error(
                            "Could not extract text from this PDF. "
                            "Please upload a text-based PDF resume."
                        )

                    else:

                        result = analyze_resume(
                            resume_text,
                            skills
                        )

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

                                st.write(
                                    "Extracted Skills:"
                                )

                                st.write(
                                    ", ".join(
                                        result["extracted_skills"]
                                    )
                                )

                                st.subheader(
                                    "💼 Recommended Job Roles"
                                )

                                for item in result["recommendations"]:

                                    st.write(
                                        f"{item['job_role']} - "
                                        f"{item['match_percentage']}%"
                                    )

                                st.info(
                                    "Please log in to view your "
                                    "complete resume analysis."
                                )

                            else:

                                st.error(
                                    "Account created, but login "
                                    "could not be completed."
                                )

                        else:

                            st.error(
                                "This email is already registered."
                            )

                except Exception as e:

                    st.error(
                        f"Registration failed: {e}"
                    )

    # LOGIN

    with login_tab:

        st.header("Student Login")

        with st.form("login_form"):

            login_email = st.text_input(
                "Email Address"
            )

            login_password = st.text_input(
                "Password",
                type="password"
            )

            login_button = st.form_submit_button(
                "Login"
            )

        if login_button:

            student = authenticate_student(
                login_email,
                login_password
            )

            if student:

                st.session_state.student = student

                st.session_state.job_match_result = None

                st.session_state.job_match_student_id = None

                st.success(
                    "Login successful!"
                )

                st.rerun()

            else:

                st.error(
                    "Invalid email or password."
                )


# ==========================================================
# 9. FOOTER
# ==========================================================

st.divider()

st.caption(
    "AI-Powered Career & Placement Assistant"
)
