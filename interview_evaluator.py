
import re
import json
import requests


# ==========================================================
# AI INTERVIEW EVALUATOR - OLLAMA QWEN3
# ==========================================================

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen3:4b"

MAX_MARKS = 25
REQUEST_TIMEOUT = 180


# ==========================================================
# 1. TEXT CLEANING
# ==========================================================

def clean_text(value):
    if value is None:
        return ""

    if isinstance(value, list):
        return ", ".join(str(item) for item in value)

    return str(value).strip()


# ==========================================================
# 2. MEANINGLESS ANSWER DETECTION
# ==========================================================

def is_meaningless_answer(answer):

    answer = clean_text(answer).lower()

    if not answer:
        return True

    words = re.findall(r"[a-zA-Z0-9]+", answer)

    if len(words) < 2:
        return True

    if len(words) >= 4:

        unique_words = set(words)

        if len(unique_words) <= 2:
            return True

    if len(words) >= 5:

        counts = {}

        for word in words:
            counts[word] = counts.get(word, 0) + 1

        if max(counts.values()) / len(words) >= 0.75:
            return True

    return False


# ==========================================================
# 3. AI EVALUATION PROMPT
# ==========================================================

def build_evaluation_prompt(
    question,
    answer,
    category="Technical",
    job_role=None
):

    role_text = job_role if job_role else "General"

    prompt = f"""
You are a fair, accurate and experienced professional
interview evaluator.

Your task is to judge the candidate's actual understanding,
not their ability to repeat textbook sentences.

INTERVIEW CATEGORY: {category}
JOB ROLE: {role_text}

QUESTION:
{question}

CANDIDATE ANSWER:
{answer}


IMPORTANT EVALUATION PRINCIPLES:

1. Understand the question and identify what it is asking.

2. Evaluate the actual meaning of the candidate's answer.

3. Accept different wording when the underlying meaning
   is correct.

4. Do not expect every answer to contain all possible
   features, examples or applications.

5. A short answer can receive high marks if it correctly
   answers the question.

6. Do not reduce marks just because an answer does not
   contain optional textbook details.

7. Give partial marks when the candidate understands
   some important concepts but misses essential points.

8. Give low marks for factual errors, contradictions
   or misunderstanding.

9. Do not reward unrelated words simply because they
   appear similar to the question.

10. Never invent concepts that the candidate did not mention.

11. For HR answers, evaluate relevance, honesty,
    communication and whether the question is answered.

12. Distinguish between a completely wrong answer and
    a correct but incomplete answer.

EXAMPLE CALIBRATION:

Question: What is Python?

Answer: Python is a programming language used to develop
software and automate tasks.

This is a correct basic definition.
It should receive a GOOD score, approximately 21-23.
Do not call it partially correct merely because it
does not list every Python feature.

Answer: Python is a high-level programming language.
It is easy to learn and used in web development,
data analysis and artificial intelligence.

This is also a correct answer.
It should receive approximately 22-24.

Answer: Python is a snake.

This is incorrect in the programming context.
It should receive 0-3.

Answer: because because because because

This is meaningless and should receive zero.

IMPORTANT:
These examples are calibration examples only.
Do not use them as fixed answers for other questions.
Evaluate every question according to its own subject.

SCORING RUBRIC:

0       = Blank, meaningless or completely irrelevant.
1-4     = Incorrect or almost no understanding.
5-9     = Very weak understanding with major mistakes.
10-14   = Partially correct with important missing concepts.
15-17   = Mostly correct but has meaningful gaps.
18-21   = Correct answer with good understanding.
22-23   = Very good and clear answer.
24-25   = Excellent, accurate and complete answer.

SCORE CONSISTENCY:

- Correct basic definitions should not automatically
  be marked as partially correct.
- Missing optional details should not cause a large
  deduction.
- Incorrect answers must not receive high marks.
- Feedback must explain the actual reason for the score.
- Do not contradict your answer_status and score.

Return ONLY valid JSON:

{{
    "score": 0,
    "answer_status": "correct",
    "feedback": "Clear explanation of the evaluation.",
    "strengths": "Correct points in the answer.",
    "improvements": "Useful suggestions for improvement."
}}

answer_status must be exactly one of:

correct
partially_correct
incorrect
irrelevant

Do not include Markdown.
Do not include any text outside JSON.
"""

    return prompt


# ==========================================================
# 4. CALL LOCAL OLLAMA AI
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
# 5. PARSE AND VALIDATE AI RESPONSE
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
                "AI returned an invalid JSON response."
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

        raise RuntimeError(
            "Invalid numerical score."
        )

    if not 0 <= score <= MAX_MARKS:

        raise RuntimeError(
            "Score outside allowed range."
        )

    feedback = clean_text(
        result.get("feedback", "")
    )

    strengths = clean_text(
        result.get("strengths", "")
    )

    improvements = clean_text(
        result.get("improvements", "")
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
            "AI returned an invalid answer status."
        )

    # ------------------------------------------------------
    # SCORE AND STATUS CONSISTENCY
    # ------------------------------------------------------

    if status == "incorrect":

        score = min(score, 4)

    elif status == "irrelevant":

        score = 0

    elif status == "partially_correct":

        score = min(score, 17)

    elif status == "correct":

        score = max(score, 18)

    if not feedback:

        feedback = "Answer evaluated by AI."

    if not strengths:

        strengths = "No specific strengths identified."

    if not improvements:

        improvements = "Try to explain the answer more clearly."

    return {

        "score": round(score),

        "answer_status": status,

        "feedback": feedback,

        "strengths": strengths,

        "improvements": improvements
    }


# ==========================================================
# 6. EVALUATE ONE ANSWER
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

    evaluation = parse_ai_response(ai_response)

    return evaluation


# ==========================================================
# 7. TECHNICAL ANSWER EVALUATION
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
# 8. HR ANSWER EVALUATION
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
# 9. COMPLETE INTERVIEW EVALUATION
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
# 10. LOCAL TESTING
# ==========================================================

if __name__ == "__main__":

    print("\nINTERVIEW EVALUATOR TESTING")

    print("=" * 60)

    test_cases = [

        (
            "What is Python?",
            "Python is a programming language used to "
            "develop software and automate tasks."
        ),

        (
            "What is Python?",
            "Python is a high-level programming language. "
            "It is easy to learn and used in web development, "
            "data analysis and artificial intelligence."
        ),

        (
            "What is Python?",
            "Python is a snake."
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

            print(
                "Strengths:",
                evaluation["strengths"]
            )

            print(
                "Improvements:",
                evaluation["improvements"]
            )

        except Exception as error:

            print("Evaluation Error:", error)

        print("-" * 60)
