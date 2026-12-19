
import re


# JOB REQUIREMENTS
JOB_REQUIREMENTS = {
    "Data Analyst": [
        "python",
        "sql",
        "excel",
        "power bi",
        "pandas",
        "statistics"
    ],

    "Python Developer": [
        "python",
        "sql",
        "django",
        "flask",
        "git",
        "oops"
    ],

    "Machine Learning Engineer": [
        "python",
        "machine learning",
        "pandas",
        "numpy",
        "scikit-learn",
        "tensorflow"
    ],

    "Web Developer": [
        "html",
        "css",
        "javascript",
        "python",
        "flask",
        "git"
    ]
}


# SKILL PATTERNS FOR RESUME EXTRACTION
SKILL_PATTERNS = {
    "python": [r"\bpython\b"],
    "java": [r"\bjava\b"],
    "sql": [r"\bsql\b"],
    "excel": [r"\bexcel\b", r"\bms excel\b"],
    "power bi": [r"\bpower\s*bi\b", r"\bpowerbi\b"],
    "machine learning": [r"\bmachine learning\b", r"\bml\b"],
    "pandas": [r"\bpandas\b"],
    "numpy": [r"\bnumpy\b"],
    "scikit-learn": [
        r"\bscikit[\s-]*learn\b",
        r"\bsklearn\b"
    ],
    "tensorflow": [r"\btensorflow\b"],
    "pytorch": [r"\bpytorch\b"],
    "html": [r"\bhtml\b"],
    "css": [r"\bcss\b"],
    "javascript": [r"\bjavascript\b"],
    "django": [r"\bdjango\b"],
    "flask": [r"\bflask\b"],
    "git": [r"\bgit\b"],
    "statistics": [r"\bstatistics\b"],
    "oops": [
        r"\boops\b",
        r"\bobject oriented programming\b"
    ],
    "data visualization": [
        r"\bdata visualization\b",
        r"\bdata visualisation\b"
    ],
    "c++": [r"\bc\+\+\b"],
    "c#": [r"\bc#\b"],
    "c": [r"(?<![a-z0-9+#])c(?![a-z0-9+#])"]
}


# NORMALIZE SKILL INPUT
def normalize_skills(skills):
    if isinstance(skills, str):
        skills = skills.split(",")

    normalized = []

    for skill in skills:
        value = str(skill).strip().lower()

        if value and value not in normalized:
            normalized.append(value)

    return normalized


# EXTRACT SKILLS FROM RESUME TEXT
def extract_skills(resume_text):
    text = (resume_text or "").lower()

    extracted = []

    for skill, patterns in SKILL_PATTERNS.items():

        for pattern in patterns:
            if re.search(pattern, text):

                extracted.append(skill)
                break

    return extracted


# COMBINE MANUAL AND EXTRACTED SKILLS
def combine_skills(entered_skills, extracted_skills):
    combined = normalize_skills(entered_skills)

    for skill in normalize_skills(extracted_skills):
        if skill not in combined:
            combined.append(skill)

    return combined


# MATCH RESUME AGAINST ONE JOB ROLE
def match_job(resume_skills, job_role):

    if job_role not in JOB_REQUIREMENTS:
        raise ValueError("Invalid job role selected.")

    student_skills = normalize_skills(resume_skills)

    required = JOB_REQUIREMENTS[job_role]

    matching = [
        skill for skill in required
        if skill in student_skills
    ]

    missing = [
        skill for skill in required
        if skill not in student_skills
    ]

    percentage = (
        len(matching) / len(required)
    ) * 100

    return matching, missing, round(percentage, 2)


# ANALYZE ALL JOB ROLES
def analyze_job_matches(resume_skills):

    results = {}

    for job_role in JOB_REQUIREMENTS:

        matching, missing, percentage = match_job(
            resume_skills,
            job_role
        )

        results[job_role] = {
            "matching_skills": matching,
            "missing_skills": missing,
            "match_percentage": percentage
        }

    return results


# RECOMMEND JOB ROLES
def recommend_jobs(resume_skills):

    matches = analyze_job_matches(resume_skills)

    recommendations = [
        {
            "job_role": role,
            "match_percentage": data["match_percentage"]
        }
        for role, data in matches.items()
        if data["match_percentage"] > 0
    ]

    recommendations.sort(
        key=lambda item: item["match_percentage"],
        reverse=True
    )

    return recommendations


# COMPLETE RESUME ANALYSIS
def analyze_resume(resume_text, entered_skills):

    extracted_skills = extract_skills(resume_text)

    combined = combine_skills(
        entered_skills,
        extracted_skills
    )

    job_matches = analyze_job_matches(combined)

    recommendations = recommend_jobs(combined)

    return {
        "extracted_skills": extracted_skills,
        "all_skills": combined,
        "job_matches": job_matches,
        "recommendations": recommendations
    }
