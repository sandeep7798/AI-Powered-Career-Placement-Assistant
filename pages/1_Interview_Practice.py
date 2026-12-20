
import streamlit as st
import random
import hashlib
import uuid

from interview_questions import get_interview_questions
from interview_evaluator import evaluate_interview

from database import (
    save_interview_result,
    get_student_interview_results,
    get_used_interview_question_ids,
    save_used_interview_questions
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
# ALL JOB ROLES
# --------------------------------

JOB_ROLES = [
    "Python Developer",
    "Java Developer",
    "Data Analyst",
    "Data Scientist",
    "Machine Learning Engineer",
    "AI Engineer",
    "Deep Learning Engineer",
    "NLP Engineer",
    "Computer Vision Engineer",
    "Data Engineer",
    "Business Intelligence Analyst",
    "Web Developer",
    "Frontend Developer",
    "Backend Developer",
    "Full Stack Developer",
    "Cloud Engineer",
    "DevOps Engineer",
    "Cybersecurity Analyst",
    "QA Engineer",
    "Automation Test Engineer",
    "Business Analyst",
    "Robotics Engineer",
    "IoT Developer",
    "Business Development Executive",
    "Marketing Executive",
    "Digital Marketing Executive",
    "HR Executive",
    "Sales Executive",
    "Accountant",
    "Finance Executive",
    "Operations Executive",
    "Customer Support Executive",
    "MIS Executive",
    "Recruitment Executive"
]


# --------------------------------
# SESSION STATE
# --------------------------------

defaults = {
    "questions": [],
    "technical_questions": [],
    "hr_questions": [],
    "answers": {},
    "technical_answers": [],
    "hr_answers": [],
    "submitted": False,
    "interview_saved": False,
    "selected_role": "",
    "evaluation": None,
    "technical_evaluation": None,
    "hr_evaluation": None,
    "interview_active": False,
    "interview_stage": "technical",
    "interview_attempt_id": None,
    "pending_interview": None,
    "interview_terminated": False,
    "release_fullscreen": False,
    "start_error": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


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
# QUESTION ID GENERATOR
# --------------------------------

def create_question_id(question):

    normalized_question = question.strip().lower()

    return hashlib.sha256(
        normalized_question.encode("utf-8")
    ).hexdigest()


# --------------------------------
# GET UNUSED QUESTIONS
# --------------------------------

def get_unused_questions(student_id, role, category):

    question_bank = get_interview_questions(
        role,
        category
    )

    question_bank = list(dict.fromkeys(question_bank))

    question_pairs = [
        (create_question_id(question), question)
        for question in question_bank
    ]

    used_ids = get_used_interview_question_ids(
        student_id,
        role,
        category
    )

    available_questions = [
        (question_id, question)
        for question_id, question in question_pairs
        if question_id not in used_ids
    ]

    return available_questions


# --------------------------------
# START INTERVIEW CALLBACK
# --------------------------------

def start_interview_callback():

    pending = st.session_state.get("pending_interview")

    if not pending:
        return

    try:

        save_used_interview_questions(
            student_id,
            pending["role"],
            "Technical",
            pending["technical_ids"]
        )

        save_used_interview_questions(
            student_id,
            pending["role"],
            "HR",
            pending["hr_ids"]
        )

        st.session_state.questions = pending["technical_questions"]

        st.session_state.technical_questions = (
            pending["technical_questions"]
        )

        st.session_state.hr_questions = (
            pending["hr_questions"]
        )

        st.session_state.answers = {}

        st.session_state.technical_answers = []
        st.session_state.hr_answers = []

        st.session_state.selected_role = pending["role"]

        st.session_state.submitted = False
        st.session_state.interview_saved = False

        st.session_state.evaluation = None
        st.session_state.technical_evaluation = None
        st.session_state.hr_evaluation = None

        st.session_state.interview_attempt_id = str(
            uuid.uuid4()
        )

        st.session_state.interview_stage = "technical"
        st.session_state.interview_active = True

        st.session_state.interview_terminated = False
        st.session_state.release_fullscreen = False

        st.session_state.pending_interview = None
        st.session_state.start_error = None

    except Exception as e:

        st.session_state.start_error = str(e)


# --------------------------------
# TERMINATE INTERVIEW CALLBACK
# --------------------------------

def terminate_interview_callback():

    if not st.session_state.get("interview_active"):
        return

    st.session_state.interview_active = False
    st.session_state.interview_terminated = True
    st.session_state.interview_stage = "terminated"
    st.session_state.submitted = False
    st.session_state.interview_saved = False

    st.session_state.questions = []
    st.session_state.answers = {}

    st.session_state.technical_answers = []
    st.session_state.hr_answers = []

    st.session_state.technical_evaluation = None
    st.session_state.hr_evaluation = None
    st.session_state.evaluation = None

    st.session_state.pending_interview = None
    st.session_state.release_fullscreen = True


# --------------------------------
# RESET INTERVIEW
# --------------------------------

def reset_interview():

    st.session_state.questions = []
    st.session_state.technical_questions = []
    st.session_state.hr_questions = []

    st.session_state.answers = {}

    st.session_state.technical_answers = []
    st.session_state.hr_answers = []

    st.session_state.submitted = False
    st.session_state.interview_saved = False

    st.session_state.evaluation = None
    st.session_state.technical_evaluation = None
    st.session_state.hr_evaluation = None

    st.session_state.interview_active = False
    st.session_state.interview_stage = "technical"
    st.session_state.interview_attempt_id = None
    st.session_state.pending_interview = None
    st.session_state.interview_terminated = False
    st.session_state.release_fullscreen = False
    st.session_state.start_error = None


# --------------------------------
# BROWSER MONITOR COMPONENT
# --------------------------------

GUARD_HTML = """
<div id="interview-guard">
    <button id="fullscreen-start" type="button">
        Enter Full Screen & Start Interview
    </button>
    <p id="guard-message"></p>
</div>
"""

GUARD_CSS = """
#fullscreen-start {
    background-color: var(--st-primary-color);
    color: white;
    border: none;
    border-radius: 8px;
    padding: 12px 20px;
    font-size: 16px;
    font-weight: 600;
    cursor: pointer;
    width: 100%;
}

#fullscreen-start:hover {
    opacity: 0.9;
}

#fullscreen-start:disabled {
    opacity: 0.5;
    cursor: not-allowed;
}

#guard-message {
    color: var(--st-text-color);
    font-size: 14px;
}
"""

GUARD_JS = """
export default function(component) {

    const {
        data,
        parentElement,
        setTriggerValue
    } = component;

    const button = parentElement.querySelector(
        "#fullscreen-start"
    );

    const message = parentElement.querySelector(
        "#guard-message"
    );

    const active = Boolean(data?.active);

    const pendingStart = Boolean(
        data?.pending_start
    );

    let violationSent = false;

    function reportViolation(reason) {

        if (!active || violationSent) {
            return;
        }

        violationSent = true;

        setTriggerValue(
            "violation",
            reason + "_" + Date.now()
        );
    }

    function handleVisibilityChange() {

        if (document.visibilityState === "hidden") {
            reportViolation("tab_switch");
        }
    }

    function handleFullscreenChange() {

        if (!document.fullscreenElement) {
            reportViolation("fullscreen_exit");
        }
    }

    function handlePageHide() {
        reportViolation("page_navigation");
    }

    function handleBeforeUnload() {
        reportViolation("page_unload");
    }

    async function handleStart() {

        button.disabled = true;

        message.textContent =
            "Entering full-screen interview mode...";

        try {

            if (!document.documentElement.requestFullscreen) {
                throw new Error(
                    "Full-screen is not supported by this browser."
                );
            }

            await document.documentElement.requestFullscreen();

            message.textContent =
                "Full-screen enabled. Starting interview...";

            setTriggerValue(
                "start",
                Date.now()
            );

        } catch (error) {

            button.disabled = false;

            message.textContent =
                "Unable to enter full screen. " +
                "Please allow full-screen mode and try again.";
        }
    }

    button.hidden = !pendingStart;

    if (pendingStart) {

        button.addEventListener(
            "click",
            handleStart
        );
    }

    if (active) {

        document.addEventListener(
            "visibilitychange",
            handleVisibilityChange
        );

        document.addEventListener(
            "fullscreenchange",
            handleFullscreenChange
        );

        window.addEventListener(
            "pagehide",
            handlePageHide
        );

        window.addEventListener(
            "beforeunload",
            handleBeforeUnload
        );
    }

    if (
        !active &&
        data?.release_fullscreen &&
        document.fullscreenElement
    ) {

        document.exitFullscreen().catch(
            () => {}
        );
    }

    return () => {

        button.removeEventListener(
            "click",
            handleStart
        );

        document.removeEventListener(
            "visibilitychange",
            handleVisibilityChange
        );

        document.removeEventListener(
            "fullscreenchange",
            handleFullscreenChange
        );

        window.removeEventListener(
            "pagehide",
            handlePageHide
        );

        window.removeEventListener(
            "beforeunload",
            handleBeforeUnload
        );
    };
}
"""

interview_guard = st.components.v2.component(
    name="career_interview_guard",
    html=GUARD_HTML,
    css=GUARD_CSS,
    js=GUARD_JS
)


# --------------------------------
# PAGE TITLE
# --------------------------------

st.title("🎤 Interview Practice")

st.write(
    "Practice Technical and HR interview questions "
    "based on your selected job role."
)

st.info(
    "Each complete interview contains two rounds: "
    "5 Technical questions and 5 HR questions."
)

st.divider()


# --------------------------------
# JOB ROLE SELECTION
# --------------------------------

role = st.selectbox(
    "Choose Job Role",
    JOB_ROLES,
    disabled=(
        st.session_state.interview_active
        or st.session_state.pending_interview is not None
    )
)


# --------------------------------
# PREPARE INTERVIEW
# --------------------------------

if st.button(
    "Prepare Full Interview",
    type="primary",
    disabled=(
        st.session_state.interview_active
        or st.session_state.pending_interview is not None
    )
):

    if student_id is None:

        st.error("Please login before starting the interview.")

    else:

        try:

            technical_available = get_unused_questions(
                student_id,
                role,
                "Technical"
            )

            hr_available = get_unused_questions(
                student_id,
                role,
                "HR"
            )

            if len(technical_available) < 5:

                st.warning(
                    "Not enough unused Technical questions. "
                    "At least 5 are required."
                )

            elif len(hr_available) < 5:

                st.warning(
                    "Not enough unused HR questions. "
                    "At least 5 are required."
                )

            else:

                selected_technical = random.sample(
                    technical_available,
                    5
                )

                selected_hr = random.sample(
                    hr_available,
                    5
                )

                st.session_state.pending_interview = {
                    "role": role,

                    "technical_ids": [
                        item[0] for item in selected_technical
                    ],

                    "technical_questions": [
                        item[1] for item in selected_technical
                    ],

                    "hr_ids": [
                        item[0] for item in selected_hr
                    ],

                    "hr_questions": [
                        item[1] for item in selected_hr
                    ]
                }

                st.rerun()

        except Exception as e:

            st.error(
                f"Unable to prepare interview: {e}"
            )


# --------------------------------
# MOUNT BROWSER MONITOR
# --------------------------------

interview_guard(
    key="interview_guard",

    data={
        "active": st.session_state.interview_active,

        "pending_start": (
            st.session_state.pending_interview is not None
        ),

        "release_fullscreen": (
            st.session_state.release_fullscreen
        )
    },

    on_start_change=start_interview_callback,

    on_violation_change=terminate_interview_callback
)


# --------------------------------
# START ERROR
# --------------------------------

if st.session_state.start_error:

    st.error(
        "Unable to start interview: "
        + st.session_state.start_error
    )


# --------------------------------
# PENDING INTERVIEW
# --------------------------------

if st.session_state.pending_interview is not None:

    st.subheader("Interview Ready")

    st.info(
        "Your Technical and HR questions are prepared. "
        "Click the button below to enter full-screen mode "
        "and start your interview."
    )


# --------------------------------
# TERMINATED MESSAGE
# --------------------------------

if st.session_state.interview_terminated:

    st.divider()

    st.error("🚫 Interview Terminated")

    st.warning(
        "You left the interview window or exited full-screen mode. "
        "Your current interview attempt has been terminated. "
        "You cannot resume this attempt."
    )

    st.caption(
        "You can start a new interview attempt. "
        "Previously reserved questions will not be repeated."
    )


# --------------------------------
# ACTIVE INTERVIEW
# --------------------------------

if st.session_state.interview_active:

    st.divider()

    stage = st.session_state.interview_stage

    if stage == "technical":

        st.subheader(
            "💻 Round 1: Technical Interview"
        )

        st.info(
            "Answer all 5 Technical questions. "
            "After submission, the HR round will start automatically."
        )

    elif stage == "hr":

        st.subheader(
            "👥 Round 2: HR Interview"
        )

        st.success(
            "Technical round completed! "
            "Now answer the 5 HR questions."
        )

    st.write(
        f"**Job Role:** {st.session_state.selected_role}"
    )

    st.write("**Total Questions: 5**")

    st.warning(
        "Leaving this interview tab or exiting full-screen "
        "will terminate your current attempt."
    )

    attempt_id = st.session_state.interview_attempt_id

    with st.form(
        key=f"interview_form_{attempt_id}_{stage}"
    ):

        current_answers = {}

        for i, question in enumerate(
            st.session_state.questions
        ):

            st.markdown(
                f"### Question {i + 1}"
            )

            st.write(question)

            answer = st.text_area(
                f"Your Answer - Question {i + 1}",
                value=st.session_state.answers.get(
                    str(i), ""
                ),
                key=f"answer_{attempt_id}_{stage}_{i}",
                height=120
            )

            current_answers[str(i)] = answer

            st.divider()

        submitted = st.form_submit_button(
            "Submit Technical Round"
            if stage == "technical"
            else "Submit HR Round",
            type="primary",
            use_container_width=True
        )

    # --------------------------------
    # EVALUATE ANSWERS USING LOCAL AI
    # --------------------------------

    if submitted:

        if student_id is None:

            st.error("Student login ID not found.")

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

            try:

                category = (
                    "Technical"
                    if stage == "technical"
                    else "HR"
                )

                # AI SEMANTIC EVALUATION
                # Pass selected job role to the evaluator.

                with st.spinner(
                    "AI is evaluating your answers. Please wait..."
                ):

                    evaluation = evaluate_interview(
                        questions,
                        answers,
                        category,
                        job_role=st.session_state.selected_role
                    )

                if stage == "technical":

                    st.session_state.technical_answers = answers

                    st.session_state.technical_evaluation = (
                        evaluation
                    )

                    st.session_state.questions = (
                        st.session_state.hr_questions
                    )

                    st.session_state.answers = {}

                    st.session_state.interview_stage = "hr"

                    st.rerun()

                else:

                    st.session_state.hr_answers = answers

                    st.session_state.hr_evaluation = (
                        evaluation
                    )

                    st.session_state.evaluation = evaluation

                    st.session_state.submitted = True

                    st.session_state.interview_active = False

                    st.session_state.interview_stage = "completed"

                    st.session_state.release_fullscreen = True

                    st.rerun()

            except Exception as e:

                st.error(
                    f"Unable to evaluate answers: {e}"
                )

                st.warning(
                    "Your answers have not been saved. "
                    "Check whether Ollama is running and "
                    "the qwen3:4b model is available."
                )


# --------------------------------
# FINAL SCORE REVIEW
# --------------------------------

if (
    st.session_state.interview_stage == "completed"
    and st.session_state.submitted
):

    technical_eval = st.session_state.technical_evaluation

    hr_eval = st.session_state.hr_evaluation

    if technical_eval and hr_eval:

        technical_score = technical_eval["total_score"]

        hr_score = hr_eval["total_score"]

        overall_score = (
            technical_score + hr_score
        )

        overall_percentage = round(
            overall_score / 250 * 100
        )

        st.divider()

        st.subheader(
            "🏆 Final Interview Results"
        )

        st.write(
            f"**Job Role:** {st.session_state.selected_role}"
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Technical Round",
                f"{technical_score}/125"
            )

        with col2:

            st.metric(
                "HR Round",
                f"{hr_score}/125"
            )

        with col3:

            st.metric(
                "Overall Score",
                f"{overall_score}/250"
            )

        st.subheader("Overall Performance")

        st.metric(
            "Percentage",
            f"{overall_percentage}%"
        )

        st.progress(
            overall_percentage / 100
        )

        if overall_percentage >= 80:

            st.success(
                "Excellent overall performance!"
            )

        elif overall_percentage >= 60:

            st.info(
                "Good performance. Keep improving!"
            )

        elif overall_percentage >= 40:

            st.warning(
                "Average performance. More practice is needed."
            )

        else:

            st.warning(
                "You need more preparation and practice."
            )

        # --------------------------------
        # TECHNICAL EVALUATION
        # --------------------------------

        st.divider()

        st.subheader(
            "💻 Technical Round Evaluation"
        )

        for i, question in enumerate(
            st.session_state.technical_questions
        ):

            score = technical_eval["individual_scores"][i]

            with st.expander(
                f"Technical Question {i + 1} - {score}/25"
            ):

                st.write(f"**{question}**")

                st.write("**Your Answer:**")

                st.write(
                    st.session_state.technical_answers[i]
                )

                st.write(f"**Score: {score}/25**")

                st.info(
                    technical_eval["feedback"][i]
                )

        # --------------------------------
        # HR EVALUATION
        # --------------------------------

        st.divider()

        st.subheader(
            "👥 HR Round Evaluation"
        )

        for i, question in enumerate(
            st.session_state.hr_questions
        ):

            score = hr_eval["individual_scores"][i]

            with st.expander(
                f"HR Question {i + 1} - {score}/25"
            ):

                st.write(f"**{question}**")

                st.write("**Your Answer:**")

                st.write(
                    st.session_state.hr_answers[i]
                )

                st.write(f"**Score: {score}/25**")

                st.info(
                    hr_eval["feedback"][i]
                )

        # --------------------------------
        # PERFORMANCE FEEDBACK
        # --------------------------------

        st.divider()

        st.subheader(
            "💡 Performance Feedback"
        )

        all_scores = (
            technical_eval["individual_scores"]
            + hr_eval["individual_scores"]
        )

        weak_questions = [
            i + 1
            for i, score in enumerate(all_scores)
            if score < 15
        ]

        if weak_questions:

            st.warning(
                "Review these low-scoring questions: "
                + ", ".join(map(str, weak_questions))
            )

        else:

            st.success(
                "No question scored below 15/25."
            )

        # UPDATED AI EVALUATION CAPTION

        st.caption(
            "Answers are evaluated using the local Qwen3 AI model "
            "based on relevance, correctness, understanding and clarity."
        )

        # --------------------------------
        # SAVE BOTH ROUND RESULTS
        # --------------------------------

        if not st.session_state.interview_saved:

            if st.button(
                "💾 Save Final Interview Results",
                type="primary",
                use_container_width=True
            ):

                try:

                    save_interview_result(
                        student_id=student_id,
                        job_role=st.session_state.selected_role,
                        category="Technical",
                        questions=st.session_state.technical_questions,
                        answers=st.session_state.technical_answers,
                        individual_scores=technical_eval[
                            "individual_scores"
                        ],
                        feedback=technical_eval["feedback"],
                        total_score=technical_score
                    )

                    save_interview_result(
                        student_id=student_id,
                        job_role=st.session_state.selected_role,
                        category="HR",
                        questions=st.session_state.hr_questions,
                        answers=st.session_state.hr_answers,
                        individual_scores=hr_eval[
                            "individual_scores"
                        ],
                        feedback=hr_eval["feedback"],
                        total_score=hr_score
                    )

                    st.session_state.interview_saved = True

                    st.success(
                        "Technical and HR results saved successfully!"
                    )

                    st.rerun()

                except Exception as e:

                    st.error(
                        f"Unable to save interview results: {e}"
                    )

        else:

            st.success(
                "Both round results have been saved successfully."
            )

        # --------------------------------
        # START ANOTHER INTERVIEW
        # --------------------------------

        if st.session_state.interview_saved:

            if st.button(
                "Start Another Interview",
                use_container_width=True
            ):

                reset_interview()

                st.rerun()


# --------------------------------
# PREVIOUS INTERVIEW HISTORY
# --------------------------------

st.divider()

st.subheader(
    "📊 Previous Interview Results"
)

if student_id is not None:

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
                        "Round Score",
                        f"{result['total_score']}/125"
                    )

                    for i, question in enumerate(
                        result["questions"]
                    ):

                        st.markdown(
                            f"**Q{i + 1}. {question}**"
                        )

                        st.write(
                            result["answers"][i]
                            if i < len(result["answers"])
                            else "Not answered"
                        )

                        if i < len(
                            result["individual_scores"]
                        ):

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
            f"Unable to load interview history: {e}"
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
