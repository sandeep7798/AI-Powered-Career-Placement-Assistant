import streamlit as st

st.set_page_config(
    page_title="AI Career and Placement Assistant",
    page_icon="🎯",
)

st.title("🎯 AI Career and Placement Assistant")
st.write("Generate questions, practice interviews, and check your skills.")

job_questions = {
    "Python Developer": [
        "What is Python?",
        "What are Python data types?",
        "Explain lists and tuples.",
        "What is object-oriented programming?",
        "What is the difference between a list and a dictionary?",
    ],
    "Data Analyst": [
        "What is data analysis?",
        "What is SQL?",
        "Explain primary key and foreign key.",
        "What is the difference between WHERE and HAVING?",
        "What is data visualization?",
    ],
    "Machine Learning Engineer": [
        "What is machine learning?",
        "Explain supervised learning.",
        "What is unsupervised learning?",
        "What is overfitting?",
        "What is the purpose of training data?",
    ],
    "Web Developer": [
        "What is HTML?",
        "What is CSS?",
        "What is JavaScript?",
        "What is responsive web design?",
        "What is the difference between frontend and backend?",
    ],
}

selected_role = st.selectbox(
    "Select your job role",
    list(job_questions.keys()),
)

# Technical interview questions
st.subheader("Technical Interview Questions")

if st.button("Generate Interview Questions"):
    for number, question in enumerate(job_questions[selected_role], start=1):
        st.write(f"{number}. {question}")

# HR questions
st.divider()
st.subheader("HR Interview Questions")

hr_questions = [
    "Tell me about yourself.",
    "What are your strengths?",
    "Why should we hire you?",
    "What are your career goals?",
    "Why do you want this job?",
]

if st.button("Generate HR Questions"):
    for number, question in enumerate(hr_questions, start=1):
        st.write(f"{number}. {question}")

# Mock interview
st.divider()
st.subheader("🎤 Mock Interview Practice")

if "mock_questions" not in st.session_state:
    st.session_state.mock_questions = []

if "mock_answers" not in st.session_state:
    st.session_state.mock_answers = {}

if "mock_index" not in st.session_state:
    st.session_state.mock_index = 0

if st.button("Start Mock Interview"):
    st.session_state.mock_questions = job_questions[selected_role]
    st.session_state.mock_answers = {}
    st.session_state.mock_index = 0

questions = st.session_state.mock_questions
question_index = st.session_state.mock_index

if questions and question_index < len(questions):
    st.write(f"Question {question_index + 1} of {len(questions)}")
    st.write(questions[question_index])

    answer = st.text_area(
        "Type your answer",
        key=f"mock_answer_{question_index}",
    )

    if st.button("Save Answer and Continue"):
        if answer.strip():
            st.session_state.mock_answers[question_index] = answer.strip()
            st.session_state.mock_index += 1
            st.rerun()
        else:
            st.warning("Please type an answer before continuing.")

elif questions and question_index >= len(questions):
    st.success("Mock interview complete!")
    st.subheader("Your answers")

    for number, question in enumerate(questions, start=1):
        st.markdown(f"**Question {number}:** {question}")
        saved_answer = st.session_state.mock_answers.get(
            number - 1,
            "No answer saved.",
        )
        st.markdown(f"**Your answer:** {saved_answer}")

# Skill gap analysis
st.divider()
st.subheader("📊 Skill Gap Analysis")
st.write("Select the skills you already have to find skills to improve.")

role_skills = {
    "Python Developer": [
        "Python",
        "SQL",
        "Git",
        "Object-Oriented Programming",
        "Problem Solving",
    ],
    "Data Analyst": [
        "SQL",
        "Python",
        "Excel",
        "Data Visualization",
        "Statistics",
    ],
    "Machine Learning Engineer": [
        "Python",
        "Statistics",
        "Machine Learning",
        "SQL",
        "Data Visualization",
    ],
    "Web Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "Git",
        "Responsive Design",
    ],
}

gap_role = st.selectbox(
    "Choose a role for skill analysis",
    list(role_skills.keys()),
    key="gap_role",
)

all_skills = sorted(
    {skill for skills in role_skills.values() for skill in skills}
)

known_skills = st.multiselect(
    "Select the skills you already have",
    all_skills,
    key="known_skills",
)

if st.button("Analyze Skill Gaps"):
    required_skills = role_skills[gap_role]
    missing_skills = [
        skill for skill in required_skills
        if skill not in known_skills
    ]

    if missing_skills:
        st.warning("Skills to improve:")
        for skill in missing_skills:
            st.write(f"- {skill}")
    else:
        st.success("You selected all the listed skills for this role!")

    matched_count = len(required_skills) - len(missing_skills)
    match_percent = round(matched_count / len(required_skills) * 100)

    st.progress(match_percent / 100)
    st.write(f"Role skill match: {match_percent}%")

st.divider()
st.caption("AI-Powered Career & Placement Assistant")