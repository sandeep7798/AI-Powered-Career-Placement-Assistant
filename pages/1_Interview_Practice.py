
import streamlit as st

from interview_questions import get_interview_questions
from interview_evaluator import evaluate_interview

from database import (
    save_interview_result,
    get_student_interview_results
)


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Interview Practice",
    page_icon="🎤",
    layout="wide"
)


# --------------------------------
# SESSION STATE
# --------------------------------

defaults = {
    "questions": [],
    "answers": {},
    "technical_answers": {},
    "hr_answers": {},
    "submitted": False,
    "interview_saved": False,
    "selected_role": "",
    "selected_category": "",
    "generated_role": "",
    "generated_category": "",
    "evaluation": None
}

for key, value in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value


# --------------------------------
# PAGE TITLE
# --------------------------------

st.title("🎤 Interview Practice")

st.write(
    "Practice technical and HR interview questions "
    "based on your selected job role."
)

st.divider()


# --------------------------------
# STUDENT LOGIN CHECK
# --------------------------------

student_id = st.session_state.get("student_id")

if student_id is None:
    student_id = st.session_state.get("user_id")

if student_id is None and isinstance(
    st.session_state.get("student"), dict
):
    student_id = st.session_state.student.get("id")


# --------------------------------
# JOB ROLE
# --------------------------------

role = st.selectbox(
    "Choose Job Role",
    [
        "Python Developer",
        "Data Analyst",
        "Machine Learning Engineer",
        "Web Developer"
    ]
)


# --------------------------------
# INTERVIEW CATEGORY
# --------------------------------

category = st.radio(
    "Select Interview Category",
    ["Technical", "HR"],
    horizontal=True
)


# --------------------------------
# SEPARATE ANSWER STORAGE
# --------------------------------

if category == "Technical":

    answer_storage = st.session_state.technical_answers

else:

    answer_storage = st.session_state.hr_answers


# --------------------------------
# GENERATE QUESTIONS
# --------------------------------

if st.button("Generate Interview Questions"):

    try:

        questions = get_interview_questions(
            role,
            category
        )

        if questions:

            st.session_state.questions = questions

            st.session_state.selected_role = role
            st.session_state.selected_category = category

            st.session_state.generated_role = role
            st.session_state.generated_category = category

            # Restore category-specific answers
            st.session_state.answers = (
                answer_storage.get(role, {}).copy()
            )

            st.session_state.submitted = False
            st.session_state.interview_saved = False
            st.session_state.evaluation = None

            st.rerun()

        else:

            st.warning(
                "No questions generated. Please try again."
            )

    except Exception as e:

        st.error(
            f"Unable to generate questions: {e}"
        )


# --------------------------------
# DISPLAY QUESTIONS
# --------------------------------

if st.session_state.questions:

    if (
        category != st.session_state.generated_category
        or role != st.session_state.generated_role
    ):

        st.info(
            "Click Generate Interview Questions "
            "to load questions for the selected role and category."
        )

    else:

        st.success(
            "Interview questions generated!"
        )

        st.subheader("Interview Questions")

        with st.form("interview_answer_form"):

            current_answers = {}

            for i, question in enumerate(
                st.session_state.questions
            ):

                st.markdown(
                    f"**Q{i+1}. {question}**"
                )

                answer = st.text_area(
                    f"Your Answer - Question {i+1}",

                    value=st.session_state.answers.get(
                        str(i), ""
                    ),

                    key=(
                        f"answer_{st.session_state.selected_role}_"
                        f"{st.session_state.selected_category}_{i}"
                    ),

                    height=120
                )

                current_answers[str(i)] = answer

            submitted = st.form_submit_button(
                "Submit Interview",
                type="primary",
                use_container_width=True
            )


        # --------------------------------
        # EVALUATE ANSWERS
        # --------------------------------

        if submitted:

            st.session_state.answers = current_answers

            # Store answers separately
            if st.session_state.selected_category == "Technical":

                st.session_state.technical_answers[
                    st.session_state.selected_role
                ] = current_answers.copy()

            else:

                st.session_state.hr_answers[
                    st.session_state.selected_role
                ] = current_answers.copy()


            if not student_id:

                st.error(
                    "Student login ID not found. "
                    "Please check login integration."
                )

            elif not any(
                answer.strip()
                for answer in current_answers.values()
            ):

                st.warning(
                    "Please answer at least one question."
                )

            else:

                questions = st.session_state.questions

                answers = [
                    current_answers.get(str(i), "")
                    for i in range(len(questions))
                ]

                # Run local evaluation
                evaluation = evaluate_interview(
                    questions,
                    answers,
                    st.session_state.selected_category
                )

                # Calculate percentage out of 100
                max_possible = 25 * len(questions)

                total_score = round(
                    evaluation["total_score"]
                    / max_possible * 100
                ) if max_possible else 0

                evaluation["percentage"] = total_score

                st.session_state.evaluation = evaluation

                st.session_state.submitted = True
                st.session_state.interview_saved = False

                st.rerun()


        # --------------------------------
        # SCORE REVIEW
        # --------------------------------

        if st.session_state.submitted:

            evaluation = st.session_state.evaluation

            if evaluation:

                st.divider()

                st.subheader(
                    "📊 Interview Score Review"
                )

                total_score = evaluation["percentage"]

                st.metric(
                    "Total Interview Score",
                    f"{total_score}/100"
                )

                st.progress(
                    total_score / 100
                )

                if total_score >= 80:

                    st.success(
                        "Excellent performance!"
                    )

                elif total_score >= 60:

                    st.info(
                        "Good performance. Keep improving!"
                    )

                elif total_score >= 40:

                    st.warning(
                        "Average performance. More practice needed."
                    )

                else:

                    st.warning(
                        "You need more preparation and practice."
                    )


                # --------------------------------
                # QUESTION-WISE SCORES
                # --------------------------------

                st.subheader(
                    "📝 Question-wise Evaluation"
                )

                for i, question in enumerate(
                    st.session_state.questions
                ):

                    with st.expander(
                        f"Question {i+1} - "
                        f"{evaluation['individual_scores'][i]}/25"
                    ):

                        st.markdown(
                            f"**{question}**"
                        )

                        st.write(
                            "**Your Answer:**"
                        )

                        st.write(
                            st.session_state.answers.get(
                                str(i), "Not answered"
                            )
                        )

                        st.write(
                            f"**Score:** "
                            f"{evaluation['individual_scores'][i]}/25"
                        )

                        st.write(
                            "**Feedback:**"
                        )

                        st.info(
                            evaluation["feedback"][i]
                        )


                # --------------------------------
                # STRENGTHS AND IMPROVEMENTS
                # --------------------------------

                st.divider()

                st.subheader(
                    "💡 Performance Feedback"
                )

                scores = evaluation["individual_scores"]

                if scores:

                    average_question_score = (
                        sum(scores) / len(scores)
                    )

                    if average_question_score >= 20:

                        st.success(
                            "Strength: Your responses scored well "
                            "under the local evaluation rules."
                        )

                    else:

                        st.write(
                            "Strengths: Review the questions where "
                            "you achieved higher marks."
                        )

                    weak_questions = [
                        i + 1
                        for i, score in enumerate(scores)
                        if score < 15
                    ]

                    if weak_questions:

                        st.warning(
                            "Areas to improve: Review questions "
                            + ", ".join(
                                map(str, weak_questions)
                            )
                        )

                    else:

                        st.success(
                            "No question scored below 15/25."
                        )

                st.caption(
                    "Evaluation is rule-based and preliminary. "
                    "It does not understand answer correctness "
                    "like an AI language model."
                )


                # --------------------------------
                # SAVE INTERVIEW RESULTS
                # --------------------------------

                if not st.session_state.interview_saved:

                    if st.button(
                        "💾 Save Interview Results",
                        type="primary",
                        use_container_width=True
                    ):

                        try:

                            result_id = save_interview_result(
                                student_id=student_id,

                                job_role=st.session_state.selected_role,

                                category=st.session_state.selected_category,

                                questions=st.session_state.questions,

                                answers=[
                                    st.session_state.answers.get(
                                        str(i), ""
                                    )
                                    for i in range(
                                        len(st.session_state.questions)
                                    )
                                ],

                                individual_scores=(
                                    evaluation["individual_scores"]
                                ),

                                feedback=evaluation["feedback"],

                                total_score=evaluation["percentage"]
                            )

                            st.session_state.interview_saved = True

                            st.success(
                                f"Interview results saved successfully! "
                                f"Result ID: {result_id}"
                            )

                            st.rerun()

                        except Exception as e:

                            st.error(
                                f"Unable to save interview: {e}"
                            )

                else:

                    st.success(
                        "Interview results already saved."
                    )


# --------------------------------
# PREVIOUS INTERVIEW HISTORY
# --------------------------------

st.divider()

st.subheader(
    "📊 Previous Interview Results"
)

if student_id:

    try:

        history = get_student_interview_results(
            student_id
        )

        if history:

            for result in history:

                with st.expander(
                    f"{result['job_role']} - "
                    f"{result['category']} - "
                    f"{result['created_at']}"
                ):

                    st.write(
                        f"**Result ID:** {result['id']}"
                    )

                    st.metric(
                        "Total Score",
                        f"{result['total_score']}/100"
                    )

                    for i, question in enumerate(
                        result["questions"]
                    ):

                        st.markdown(
                            f"**Q{i+1}. {question}**"
                        )

                        st.write(
                            result["answers"][i]
                            if i < len(result["answers"])
                            else "Not answered"
                        )

                        if i < len(result["individual_scores"]):

                            st.write(
                                f"Score: "
                                f"{result['individual_scores'][i]}/25"
                            )

                        if i < len(result["feedback"]):

                            st.info(
                                result["feedback"][i]
                            )

        else:

            st.info(
                "No previous interview attempts found."
            )

    except Exception as e:

        st.error(
            f"Unable to load history: {e}"
        )

else:

    st.info(
        "Login to view your interview history."
    )


# --------------------------------
# FOOTER
# --------------------------------

st.caption(
    "AI-Powered Career & Placement Assistant"
)
