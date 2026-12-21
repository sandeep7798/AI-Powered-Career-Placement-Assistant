
import re
import json
import requests
import streamlit as st


# ==========================================================
# AI INTERVIEW EVALUATOR - DUAL MODE
# LOCAL: OLLAMA QWEN3 4B
# CLOUD: RULE-BASED EVALUATION
# ==========================================================

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen3:4b"

MAX_MARKS = 25
REQUEST_TIMEOUT = 180


# ==========================================================
# 1. EVALUATION MODE
# ==========================================================

def get_evaluation_mode():

    try:
        evaluation_settings = st.secrets.get(
            "evaluation", {}
        )

        mode = evaluation_settings.get(
            "mode", "ollama"
        )

        mode = str(mode).lower().strip()

        if mode in ["ollama", "basic"]:
            return mode

    except Exception:
        pass

    return "ollama"


# ==========================================================
# 2. TEXT CLEANING
# ==========================================================

def clean_text(value):

    if value is None:
        return ""

    if isinstance(value, list):
        return ", ".join(str(item) for item in value)

    return str(value).strip()


# ==========================================================
# 3. MEANINGLESS ANSWER DETECTION
# ==========================================================

def is_meaningless_answer(answer):

    answer = clean_text(answer).lower()

    if not answer:
        return True

    words = re.findall(r"[a-zA-Z0-9]+", answer)

    if len(words) < 2:
        return True

    if len(words) >= 4:

        if len(set(words)) <= 2:
            return True

    if len(words) >= 5:

        counts = {}

        for word in words:
            counts[word] = counts.get(word, 0) + 1

        if max(counts.values()) / len(words) >= 0.75:
            return True

    return False


# ==========================================================
# 4. BASIC CLOUD EVALUATION
# ==========================================================

def evaluate_basic_answer(
    question,
    answer,
    category="Technical",
    job_role=None
):

    question = clean_text(question).lower()
    answer = clean_text(answer)

    words = re.findall(
        r"[a-zA-Z0-9]+",
        answer.lower()
    )

    word_count = len(words)

    if is_meaningless_answer(answer):

        return {
            "score": 0,
            "answer_status": "irrelevant",
            "feedback": (
                "Your answer is empty, too short, "
                "or contains repeated meaningless words."
            ),
            "strengths": "",
            "improvements": (
                "Provide a meaningful answer related "
                "to the interview question."
            )
        }

    score = 5

    # Answer length
    if word_count >= 10:
        score += 3

    if word_count >= 20:
        score += 2

    if word_count >= 35:
        score += 1

    # Sentence structure
    sentences = re.split(
        r"[.!?]+",
        answer
    )

    meaningful_sentences = [
        sentence.strip()
        for sentence in sentences
        if len(sentence.strip()) > 5
    ]

    if len(meaningful_sentences) >= 2:
        score += 2

    # Explanation indicators
    explanation_words = [
        "because",
        "example",
        "such as",
        "used for",
        "which",
        "therefore",
        "also",
        "first",
        "second"
    ]

    lower_answer = answer.lower()

    if any(
        phrase in lower_answer
        for phrase in explanation_words
    ):
        score += 2

    # Question keyword relevance
    stopwords = {
        "what", "is", "are", "the", "a", "an",
        "of", "in", "on", "for", "to", "and",
        "or", "how", "why", "does", "do",
        "difference", "between", "explain",
        "describe", "your", "with", "can"
    }

    question_words = {
        word
        for word in re.findall(
            r"[a-zA-Z0-9]+",
            question
        )
        if word not in stopwords and len(word) > 2
    }

    answer_words = set(words)

    matched_words = question_words.intersection(
        answer_words
    )

    if question_words:

        relevance = (
            len(matched_words) / len(question_words)
        )

        if relevance >= 0.5:
            score += 5

        elif relevance > 0:
            score += 3

    # HR response indicators
    if category.lower() == "hr":

        hr_indicators = [
            "i am",
            "i have",
            "i worked",
            "my experience",
            "my strength",
            "my goal",
            "i learned",
            "i want",
            "i believe"
        ]

        if any(
            phrase in lower_answer
            for phrase in hr_indicators
        ):
            score += 2

    score = min(score, 17)

    # Basic mode cannot verify factual correctness.
    status = "partially_correct"

    feedback = (
        "This is an estimated rule-based evaluation. "
        "Your answer has been assessed using its length, "
        "structure and keyword relevance. "
        "Technical correctness has not been verified by AI."
    )

    strengths = (
        f"You provided {word_count} words. "
        "The system identified a meaningful response."
    )

    improvements = (
        "Improve your answer by explaining the main concept, "
        "adding accurate details and providing an example "
        "where appropriate."
    )

    return {
        "score": score,
        "answer_status": status,
        "feedback": feedback,
        "strengths": strengths,
        "improvements": improvements
    }


# ==========================================================
# 5. AI EVALUATION PROMPT
# ==========================================================

def build_evaluation_prompt(
    question,
    answer,
    category="Technical",
    job_role=None
):

    role_text = job_role if job_role else "General"

    prompt = f"""
You are a fair and accurate professional
interview evaluator.

INTERVIEW CATEGORY: {category}
JOB ROLE: {role_text}

QUESTION:
{question}

CANDIDATE ANSWER:
{answer}

Evaluate the actual understanding of the candidate.

Accept different wording when the meaning is correct.

A short correct answer can receive high marks.

Give partial marks for incomplete understanding.

Give low marks for factual errors or irrelevant answers.

Do not invent concepts that the candidate did not mention.

SCORING:

0-4: Incorrect or meaningless.
5-9: Very weak.
10-14: Partially correct.
15-17: Mostly correct with gaps.
18-21: Correct with good understanding.
22-23: Very good.
24-25: Excellent.

Return ONLY valid JSON:

{{
    "score": 0,
    "answer_status": "correct",
    "feedback": "Evaluation explanation.",
    "strengths": "Correct points.",
    "improvements": "Suggestions."
}}

answer_status must be exactly one of:

correct
partially_correct
incorrect
irrelevant

Do not include Markdown.
Do not include text outside JSON.
"""

    return prompt


# ==========================================================
# 6. CALL LOCAL OLLAMA
# ==========================================================

def call_ollama(prompt):

    payload = {

        "model": MODEL_NAME,

        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],

        "stream": False,

        "think": False,

        "format": "json",

        "options": {
            "temperature": 0.1,
            "num_predict": 600
        }
    }

    try:

        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=REQUEST_TIMEOUT
        )

        response.raise_for_status()

        data = response.json()

        ai_response = data.get(
            "message", {}
        ).get("content", "")

        if not ai_response.strip():

            raise RuntimeError(
                "Ollama returned an empty response."
            )

        return ai_response

    except requests.exceptions.ConnectionError:

        raise RuntimeError(
            "Cannot connect to Ollama. "
            "Please make sure Ollama is running."
        )

    except requests.exceptions.Timeout:

        raise RuntimeError(
            "AI evaluation timed out. Please try again."
        )

    except requests.exceptions.RequestException as error:

        raise RuntimeError(
            f"Ollama API error: {error}"
        )


# ==========================================================
# 7. PARSE AND VALIDATE AI RESPONSE
# ==========================================================

def parse_ai_response(ai_response):

    try:

        result = json.loads(ai_response)

    except json.JSONDecodeError:

        match = re.search(
            r"\{.*\}",
            ai_response,
            re.DOTALL
        )

        if not match:

            raise RuntimeError(
                "AI returned invalid JSON."
            )

        result = json.loads(match.group(0))

    if not isinstance(result, dict):

        raise RuntimeError(
            "AI response must be a JSON object."
        )

    score = result.get("score")

    if isinstance(score, bool):

        raise RuntimeError("Invalid AI score.")

    try:

        score = float(score)

    except (TypeError, ValueError):

        raise RuntimeError("Invalid numerical score.")

    if not 0 <= score <= MAX_MARKS:

        raise RuntimeError(
            "Score outside allowed range."
        )

    status = clean_text(
        result.get("answer_status", "")
    ).lower()

    allowed_statuses = [
        "correct",
        "partially_correct",
        "incorrect",
        "irrelevant"
    ]

    if status not in allowed_statuses:

        raise RuntimeError(
            "AI returned invalid answer status."
        )

    if status == "incorrect":
        score = min(score, 4)

    elif status == "irrelevant":
        score = 0

    elif status == "partially_correct":
        score = min(score, 17)

    elif status == "correct":
        score = max(score, 18)

    feedback = clean_text(
        result.get("feedback", "")
    )

    strengths = clean_text(
        result.get("strengths", "")
    )

    improvements = clean_text(
        result.get("improvements", "")
    )

    return {
        "score": round(score),
        "answer_status": status,
        "feedback": feedback or "Answer evaluated by AI.",
        "strengths": strengths or "No specific strengths identified.",
        "improvements": improvements or "Try to explain more clearly."
    }


# ==========================================================
# 8. EVALUATE ONE ANSWER
# ==========================================================

def evaluate_answer(
    question,
    answer,
    category="Technical",
    job_role=None
):

    question = clean_text(question)
    answer = clean_text(answer)

    if not question:

        raise ValueError(
            "Interview question is missing."
        )

    mode = get_evaluation_mode()

    if mode == "basic":

        return evaluate_basic_answer(
            question=question,
            answer=answer,
            category=category,
            job_role=job_role
        )

    if is_meaningless_answer(answer):

        return {
            "score": 0,
            "answer_status": "irrelevant",
            "feedback": (
                "Invalid or incomplete answer. "
                "Please provide a meaningful explanation."
            ),
            "strengths": "",
            "improvements": (
                "Read the question carefully and provide "
                "a relevant answer."
            )
        }

    prompt = build_evaluation_prompt(
        question=question,
        answer=answer,
        category=category,
        job_role=job_role
    )

    ai_response = call_ollama(prompt)

    return parse_ai_response(ai_response)


# ==========================================================
# 9. TECHNICAL ANSWER EVALUATION
# ==========================================================

def evaluate_technical_answer(
    question,
    answer,
    job_role=None
):

    return evaluate_answer(
        question=question,
        answer=answer,
        category="Technical",
        job_role=job_role
    )


# ==========================================================
# 10. HR ANSWER EVALUATION
# ==========================================================

def evaluate_hr_answer(
    question,
    answer,
    job_role=None
):

    return evaluate_answer(
        question=question,
        answer=answer,
        category="HR",
        job_role=job_role
    )


# ==========================================================
# 11. COMPLETE INTERVIEW EVALUATION
# ==========================================================

def evaluate_interview(
    questions,
    answers,
    category="Technical",
    job_role=None
):

    if len(questions) != len(answers):

        raise ValueError(
            "Number of questions and answers must match."
        )

    results = []
    individual_scores = []
    feedback_list = []

    total_score = 0

    for index, (question, answer) in enumerate(
        zip(questions, answers),
        start=1
    ):

        evaluation = evaluate_answer(
            question=question,
            answer=answer,
            category=category,
            job_role=job_role
        )

        score = evaluation["score"]

        total_score += score

        individual_scores.append(score)

        feedback_item = {

            "question": question,
            "answer": answer,
            "score": score,
            "answer_status": evaluation["answer_status"],
            "feedback": evaluation["feedback"],
            "strengths": evaluation["strengths"],
            "improvements": evaluation["improvements"]
        }

        feedback_list.append(feedback_item)

        results.append({

            "question_number": index,
            **feedback_item

        })

    maximum_score = len(questions) * MAX_MARKS

    percentage = (
        (total_score / maximum_score) * 100
        if maximum_score > 0
        else 0
    )

    return {

        "results": results,
        "individual_scores": individual_scores,
        "feedback": feedback_list,
        "total_score": total_score,
        "maximum_score": maximum_score,
        "percentage": round(percentage, 2)

    }


# ==========================================================
# 12. LOCAL TESTING
# ==========================================================

if __name__ == "__main__":

    print("\nINTERVIEW EVALUATOR TESTING")
    print("=" * 60)

    print("Evaluation mode:", get_evaluation_mode())

    test_cases = [

        (
            "What is Python?",
            "Python is a programming language used "
            "to develop software and automate tasks."
        ),

        (
            "What is list comprehension?",
            "List comprehension is a concise way to "
            "create lists using an expression and iteration."
        ),

        (
            "What is Python?",
            "because because because because"
        )

    ]

    for question, answer in test_cases:

        print("\nQuestion:", question)
        print("Answer:", answer)

        try:

            evaluation = evaluate_technical_answer(
                question,
                answer
            )

            print(
                "Score:",
                evaluation["score"],
                "/ 25"
            )

            print(
                "Status:",
                evaluation["answer_status"]
            )

            print(
                "Feedback:",
                evaluation["feedback"]
            )

        except Exception as error:

            print("Evaluation Error:", error)

        print("-" * 60)
