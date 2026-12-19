
import re


# --------------------------------
# TEXT PROCESSING
# --------------------------------

def clean_text(text):
    text = str(text or "").lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


# --------------------------------
# ANSWER EVALUATION
# --------------------------------

def evaluate_answer(question, answer, category):

    if not answer or not answer.strip():
        return {
            "score": 0,
            "feedback": "No answer provided. Please attempt this question."
        }

    cleaned_answer = clean_text(answer)
    words = cleaned_answer.split()
    word_count = len(words)

    score = 0
    feedback = []

    # 1. Answer completeness (10 marks)

    if word_count >= 60:
        score += 10
    elif word_count >= 40:
        score += 8
    elif word_count >= 25:
        score += 6
    elif word_count >= 10:
        score += 4
    else:
        score += 2
        feedback.append("Provide a more complete answer.")

    # 2. Explanation depth (6 marks)

    explanation_words = [
        "because", "therefore", "however",
        "process", "method", "reason",
        "using", "through", "helps",
        "works", "important", "result"
    ]

    explanation_count = sum(
        1 for word in explanation_words if word in words
    )

    if explanation_count >= 4:
        score += 6
    elif explanation_count >= 2:
        score += 4
    elif explanation_count >= 1:
        score += 2
    else:
        score += 0
        feedback.append("Explain your answer in more detail.")

    # 3. Examples and practical explanation (3 marks)

    example_words = [
        "example", "such as", "for instance",
        "project", "experience", "developed",
        "implemented", "used"
    ]

    if any(phrase in cleaned_answer for phrase in example_words):
        score += 3
    else:
        feedback.append("Include a practical example.")

    # 4. Answer structure and clarity (3 marks)

    structure_words = [
        "first", "second", "finally",
        "also", "additionally", "conclusion",
        "overall", "summary"
    ]

    structure_count = sum(
        1 for word in structure_words if word in words
    )

    if structure_count >= 2:
        score += 3
    elif structure_count == 1:
        score += 2
    else:
        score += 1
        feedback.append("Organize your answer more clearly.")

    # 5. Category-specific explanation (3 marks)

    if category == "Technical":

        technical_words = [
            "algorithm", "data", "system",
            "function", "model", "programming",
            "database", "python", "machine",
            "learning", "code", "software"
        ]

        relevant_count = sum(
            1 for word in technical_words if word in words
        )

    else:

        hr_words = [
            "team", "goal", "career", "skills",
            "communication", "learning",
            "leadership", "responsibility",
            "strength", "experience", "company",
            "challenge"
        ]

        relevant_count = sum(
            1 for word in hr_words if word in words
        )

    if relevant_count >= 3:
        score += 3
    elif relevant_count >= 1:
        score += 2
    else:
        feedback.append(
            "Include relevant concepts or personal experiences."
        )

    # Maximum score: 25

    score = min(score, 25)

    # Overall feedback

    if score >= 20:
        feedback.insert(
            0, "Good response. Continue improving your explanation."
        )
    elif score >= 12:
        feedback.insert(
            0, "Average response. More detail would improve your answer."
        )
    else:
        feedback.insert(
            0, "Your answer needs improvement."
        )

    return {
        "score": score,
        "feedback": " ".join(feedback)
    }


# --------------------------------
# EVALUATE COMPLETE INTERVIEW
# --------------------------------

def evaluate_interview(questions, answers, category):

    individual_scores = []
    feedback = []

    for question, answer in zip(questions, answers):

        result = evaluate_answer(
            question,
            answer,
            category
        )

        individual_scores.append(result["score"])
        feedback.append(result["feedback"])

    total_score = sum(individual_scores)

    return {
        "individual_scores": individual_scores,
        "feedback": feedback,
        "total_score": total_score
    }
