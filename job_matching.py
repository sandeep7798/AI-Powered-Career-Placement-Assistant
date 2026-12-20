
import re


# ==========================================================
# 1. JOB ROLE DATABASE - 34 JOB ROLES
# ==========================================================

JOB_REQUIREMENTS = {

    # ---------------- TECHNICAL ROLES ----------------

    "Python Developer": {
        "skills": ["python", "sql", "oops", "git", "django", "flask"],
        "keywords": ["api", "backend", "automation", "debugging", "database"]
    },

    "Java Developer": {
        "skills": ["java", "sql", "oops", "git"],
        "keywords": ["spring boot", "hibernate", "backend", "api", "jdbc"]
    },

    "Data Analyst": {
        "skills": ["python", "sql", "excel", "pandas", "statistics", "power bi"],
        "keywords": ["data analysis", "data cleaning", "visualization", "dashboard", "reporting"]
    },

    "Data Scientist": {
        "skills": ["python", "sql", "pandas", "numpy", "statistics", "scikit-learn"],
        "keywords": ["data science", "predictive modeling", "data analysis", "visualization"]
    },

    "Machine Learning Engineer": {
        "skills": ["python", "machine learning", "pandas", "numpy", "scikit-learn", "tensorflow"],
        "keywords": ["model training", "model evaluation", "feature engineering", "prediction"]
    },

    "AI Engineer": {
        "skills": ["python", "machine learning", "tensorflow", "pytorch", "numpy"],
        "keywords": ["artificial intelligence", "deep learning", "nlp", "computer vision", "generative ai"]
    },

    "Deep Learning Engineer": {
        "skills": ["python", "tensorflow", "pytorch", "numpy", "machine learning"],
        "keywords": ["neural networks", "cnn", "rnn", "deep learning", "model training"]
    },

    "NLP Engineer": {
        "skills": ["python", "machine learning", "pytorch", "tensorflow"],
        "keywords": ["nlp", "natural language processing", "text processing", "transformers", "tokenization"]
    },

    "Computer Vision Engineer": {
        "skills": ["python", "opencv", "tensorflow", "pytorch", "numpy"],
        "keywords": ["computer vision", "image processing", "object detection", "image classification"]
    },

    "Data Engineer": {
        "skills": ["python", "sql", "pandas", "git"],
        "keywords": ["etl", "data pipeline", "data warehouse", "database", "data integration"]
    },

    "Business Intelligence Analyst": {
        "skills": ["sql", "excel", "power bi", "statistics"],
        "keywords": ["dashboard", "business intelligence", "reporting", "data visualization"]
    },

    "Web Developer": {
        "skills": ["html", "css", "javascript", "python", "git"],
        "keywords": ["web development", "responsive design", "frontend", "backend", "api"]
    },

    "Frontend Developer": {
        "skills": ["html", "css", "javascript"],
        "keywords": ["frontend", "responsive design", "user interface", "web development"]
    },

    "Backend Developer": {
        "skills": ["python", "java", "sql", "git", "django", "flask"],
        "keywords": ["backend", "api", "server", "database", "authentication"]
    },

    "Full Stack Developer": {
        "skills": ["html", "css", "javascript", "python", "sql", "git"],
        "keywords": ["frontend", "backend", "full stack", "api", "web development"]
    },

    "Cloud Engineer": {
        "skills": ["python", "linux", "git"],
        "keywords": ["cloud computing", "aws", "azure", "deployment", "docker"]
    },

    "DevOps Engineer": {
        "skills": ["python", "linux", "git"],
        "keywords": ["devops", "ci/cd", "docker", "kubernetes", "automation"]
    },

    "Cybersecurity Analyst": {
        "skills": ["python", "linux", "networking"],
        "keywords": ["cybersecurity", "network security", "vulnerability", "security monitoring"]
    },

    "QA Engineer": {
        "skills": ["python", "java", "sql"],
        "keywords": ["testing", "test cases", "bug tracking", "automation testing", "quality assurance"]
    },

    "Automation Test Engineer": {
        "skills": ["python", "java", "sql"],
        "keywords": ["selenium", "automation testing", "test scripts", "pytest", "test automation"]
    },

    "Business Analyst": {
        "skills": ["excel", "sql", "power bi"],
        "keywords": ["business analysis", "requirements", "documentation", "reporting", "stakeholders"]
    },

    "Robotics Engineer": {
        "skills": ["python", "c", "c++"],
        "keywords": ["robotics", "automation", "sensors", "control systems", "embedded systems"]
    },

    "IoT Developer": {
        "skills": ["python", "c", "c++"],
        "keywords": ["iot", "sensors", "embedded systems", "mqtt", "automation"]
    },

    # ---------------- BUSINESS AND GENERAL ROLES ----------------

    "Business Development Executive": {
        "skills": ["communication", "sales", "negotiation", "crm", "excel"],
        "keywords": ["business development", "lead generation", "client acquisition", "customer relationship", "revenue growth"]
    },

    "Marketing Executive": {
        "skills": ["communication", "marketing", "market research", "excel", "creativity"],
        "keywords": ["marketing strategy", "brand awareness", "campaign management", "market analysis", "promotion"]
    },

    "Digital Marketing Executive": {
        "skills": ["digital marketing", "seo", "sem", "social media marketing", "content writing"],
        "keywords": ["google analytics", "email marketing", "online advertising", "campaign optimization", "search engine optimization"]
    },

    "HR Executive": {
        "skills": ["communication", "human resources", "ms office", "excel", "interpersonal skills"],
        "keywords": ["employee engagement", "hr operations", "employee relations", "hr administration", "performance management"]
    },

    "Sales Executive": {
        "skills": ["sales", "communication", "negotiation", "customer service", "crm"],
        "keywords": ["sales targets", "client management", "lead generation", "product promotion", "customer acquisition"]
    },

    "Accountant": {
        "skills": ["accounting", "tally", "excel", "bookkeeping", "financial reporting"],
        "keywords": ["accounts payable", "accounts receivable", "balance sheet", "gst", "financial statements"]
    },

    "Finance Executive": {
        "skills": ["finance", "accounting", "excel", "financial analysis", "statistics"],
        "keywords": ["budgeting", "financial planning", "cost analysis", "financial reporting", "risk analysis"]
    },

    "Operations Executive": {
        "skills": ["operations management", "communication", "excel", "problem solving", "teamwork"],
        "keywords": ["process improvement", "operations planning", "workflow management", "coordination", "quality control"]
    },

    "Customer Support Executive": {
        "skills": ["communication", "customer service", "problem solving", "ms office", "time management"],
        "keywords": ["customer support", "client assistance", "complaint resolution", "customer satisfaction", "query handling"]
    },

    "MIS Executive": {
        "skills": ["excel", "sql", "power bi", "data analysis", "reporting"],
        "keywords": ["management information system", "data reporting", "dashboard", "data management", "report generation"]
    },

    "Recruitment Executive": {
        "skills": ["communication", "human resources", "recruitment", "interviewing", "ms office"],
        "keywords": ["talent acquisition", "candidate screening", "job posting", "interview coordination", "resume screening"]
    }
}


# ==========================================================
# 2. SKILL EXTRACTION PATTERNS
# ==========================================================

SKILL_PATTERNS = {

    # Programming languages

    "python": [r"\bpython\b"],
    "java": [r"\bjava\b"],
    "c++": [r"\bc\+\+\b"],
    "c#": [r"\bc#\b"],
    "c": [r"(?<![a-z0-9+#])c(?![a-z0-9+#])"],

    "javascript": [r"\bjavascript\b"],
    "typescript": [r"\btypescript\b"],

    # Web development

    "html": [r"\bhtml5?\b"],
    "css": [r"\bcss3?\b"],
    "react": [r"\breact(?:\.js)?\b"],
    "node.js": [r"\bnode\.?js\b"],

    # Databases

    "sql": [r"\bsql\b"],
    "mongodb": [r"\bmongodb\b"],
    "mysql": [r"\bmysql\b"],
    "postgresql": [r"\bpostgresql\b"],

    # Data analysis

    "excel": [r"\bexcel\b", r"\bms excel\b"],
    "power bi": [r"\bpower\s*bi\b", r"\bpowerbi\b"],
    "tableau": [r"\btableau\b"],
    "pandas": [r"\bpandas\b"],
    "numpy": [r"\bnumpy\b"],
    "scikit-learn": [r"\bscikit[\s-]*learn\b", r"\bsklearn\b"],
    "statistics": [r"\bstatistics\b"],
    "data visualization": [r"\bdata visuali[sz]ation\b"],

    # AI and ML

    "tensorflow": [r"\btensorflow\b"],
    "pytorch": [r"\bpytorch\b"],
    "keras": [r"\bkeras\b"],
    "opencv": [r"\bopencv\b"],
    "machine learning": [r"\bmachine learning\b"],
    "deep learning": [r"\bdeep learning\b"],
    "nlp": [r"\bnlp\b", r"\bnatural language processing\b"],

    # Development tools

    "git": [r"\bgit\b", r"\bgithub\b"],
    "django": [r"\bdjango\b"],
    "flask": [r"\bflask\b"],
    "streamlit": [r"\bstreamlit\b"],
    "fastapi": [r"\bfastapi\b"],

    # Cloud and operating systems

    "linux": [r"\blinux\b"],
    "docker": [r"\bdocker\b"],
    "kubernetes": [r"\bkubernetes\b"],
    "aws": [r"\baws\b", r"\bamazon web services\b"],
    "azure": [r"\bazure\b"],
    "networking": [r"\bnetworking\b"],

    # Testing and hardware

    "selenium": [r"\bselenium\b"],
    "pytest": [r"\bpytest\b"],
    "arduino": [r"\barduino\b"],
    "raspberry pi": [r"\braspberry pi\b"],

    # Programming concepts

    "oops": [
        r"\boops\b",
        r"\bobject oriented programming\b"
    ],

    # Business and general skills

    "communication": [
        r"\bcommunication\b",
        r"\bverbal communication\b",
        r"\bwritten communication\b"
    ],

    "sales": [r"\bsales\b"],
    "negotiation": [r"\bnegotiation\b"],
    "crm": [
        r"\bcrm\b",
        r"\bcustomer relationship management\b"
    ],

    "marketing": [r"\bmarketing\b"],
    "digital marketing": [r"\bdigital marketing\b"],
    "market research": [r"\bmarket research\b"],
    "seo": [
        r"\bseo\b",
        r"\bsearch engine optimization\b"
    ],
    "sem": [
        r"\bsem\b",
        r"\bsearch engine marketing\b"
    ],
    "social media marketing": [
        r"\bsocial media marketing\b"
    ],
    "content writing": [r"\bcontent writing\b"],

    "human resources": [
        r"\bhuman resources\b",
        r"\bhr\b"
    ],

    "recruitment": [
        r"\brecruitment\b",
        r"\btalent acquisition\b"
    ],

    "interviewing": [r"\binterviewing\b"],

    "accounting": [r"\baccounting\b"],
    "tally": [r"\btally\b"],
    "bookkeeping": [r"\bbookkeeping\b"],
    "financial reporting": [r"\bfinancial reporting\b"],
    "finance": [r"\bfinance\b"],
    "financial analysis": [r"\bfinancial analysis\b"],

    "operations management": [
        r"\boperations management\b"
    ],

    "customer service": [
        r"\bcustomer service\b",
        r"\bcustomer support\b"
    ],

    "problem solving": [
        r"\bproblem solving\b",
        r"\bproblem-solving\b"
    ],

    "teamwork": [r"\bteamwork\b"],
    "leadership": [r"\bleadership\b"],
    "creativity": [r"\bcreativity\b"],

    "interpersonal skills": [
        r"\binterpersonal skills\b"
    ],

    "time management": [
        r"\btime management\b"
    ],

    "ms office": [
        r"\bms office\b",
        r"\bmicrosoft office\b"
    ]
}


# ==========================================================
# 3. KEYWORD DATABASE
# ==========================================================

IMPORTANT_KEYWORDS = [

    "project",
    "internship",
    "experience",
    "teamwork",
    "problem solving",
    "communication",
    "leadership",
    "development",
    "implementation",
    "testing",
    "deployment",
    "database",
    "api",
    "automation",
    "analysis",
    "optimization",
    "documentation",
    "research",
    "certification",
    "training",
    "machine learning",
    "deep learning",
    "data analysis",
    "web development",
    "cloud computing",
    "software development",

    # Business keywords

    "marketing",
    "sales",
    "business development",
    "customer service",
    "human resources",
    "recruitment",
    "accounting",
    "finance",
    "financial reporting",
    "market research",
    "lead generation",
    "client management",
    "employee engagement",
    "operations management",
    "digital marketing"
]


# ==========================================================
# 4. NORMALIZE SKILLS
# ==========================================================

def normalize_skills(skills):

    if isinstance(skills, str):
        skills = skills.split(",")

    normalized = []

    for skill in skills or []:

        value = str(skill).strip().lower()

        if value and value not in normalized:
            normalized.append(value)

    return normalized


# ==========================================================
# 5. EXTRACT SKILLS
# ==========================================================

def extract_skills(resume_text):

    text = (resume_text or "").lower()

    extracted = []

    for skill, patterns in SKILL_PATTERNS.items():

        for pattern in patterns:

            if re.search(pattern, text):

                extracted.append(skill)
                break

    return extracted


# ==========================================================
# 6. PROJECT SECTION EXTRACTION
# ==========================================================

def extract_projects(resume_text):

    lines = (resume_text or "").splitlines()

    project_heading = re.compile(
        r"^\s*(projects?|academic projects?|personal projects?|"
        r"key projects?|project experience)\s*[:\-]?\s*$",
        re.IGNORECASE
    )

    other_heading = re.compile(
        r"^\s*(skills?|technical skills|education|"
        r"experience|work experience|internships?|"
        r"certifications?|achievements?|languages?|"
        r"interests?|summary|objective|contact|"
        r"declaration|technical profile|"
        r"professional summary)\s*[:\-]?\s*$",
        re.IGNORECASE
    )

    project_lines = []

    inside_projects = False

    for line in lines:

        cleaned = line.strip()

        if not cleaned:
            continue

        if project_heading.match(cleaned):

            inside_projects = True
            continue

        if inside_projects and other_heading.match(cleaned):

            break

        if inside_projects:

            project_lines.append(cleaned)

    return project_lines[:50]


# ==========================================================
# 7. PROJECT ANALYSIS
# ==========================================================

def analyze_projects(resume_text):

    project_lines = extract_projects(resume_text)

    project_text = " ".join(project_lines).lower()

    project_skills = extract_skills(project_text)

    action_words = (
        "developed",
        "built",
        "created",
        "designed",
        "implemented",
        "used",
        "trained",
        "analyzed",
        "analysed",
        "integrated",
        "deployed",
        "worked",
        "the system",
        "this project",
        "application allows"
    )

    project_titles = []

    for line in project_lines:

        cleaned = line.strip()

        if len(cleaned) < 5:
            continue

        if cleaned.startswith(("-", "•", "*", "▪")):
            continue

        lower_line = cleaned.lower()

        if any(
            lower_line.startswith(word)
            for word in action_words
        ):
            continue

        if len(cleaned) > 110:
            continue

        if cleaned.endswith((".", ";")):
            continue

        project_titles.append(cleaned)

    return {

        "project_lines": project_lines,
        "project_count": len(project_titles),
        "project_titles": project_titles,
        "project_skills": project_skills,
        "project_text": project_text
    }


# ==========================================================
# 8. KEYWORD ANALYSIS
# ==========================================================

def analyze_keywords(resume_text):

    text = (resume_text or "").lower()

    found = []
    missing = []

    for keyword in IMPORTANT_KEYWORDS:

        pattern = (
            r"(?<!\w)"
            + re.escape(keyword)
            + r"(?!\w)"
        )

        if re.search(pattern, text):

            found.append(keyword)

        else:

            missing.append(keyword)

    return {

        "found_keywords": found,
        "missing_keywords": missing
    }


# ==========================================================
# 9. RESUME SECTION ANALYSIS
# ==========================================================

def analyze_resume_sections(resume_text):

    text = (resume_text or "").lower()

    sections = {

        "Contact Information": [
            "email",
            "phone",
            "mobile",
            "@"
        ],

        "Education": [
            "education",
            "qualification",
            "b.tech",
            "degree",
            "b.com",
            "b.sc",
            "bba",
            "bca",
            "mba",
            "mca",
            "bachelor"
        ],

        "Skills": [
            "skills",
            "technical skills",
            "programming"
        ],

        "Projects": [
            "projects",
            "academic project",
            "personal project"
        ],

        "Experience": [
            "experience",
            "internship",
            "work experience"
        ],

        "Certifications": [
            "certification",
            "certifications",
            "courses"
        ],

        "Achievements": [
            "achievement",
            "awards",
            "accomplishments"
        ]
    }

    result = {}

    for section, terms in sections.items():

        result[section] = any(
            term in text for term in terms
        )

    return result


# ==========================================================
# 10. EXPERIENCE ANALYSIS
# ==========================================================

def analyze_experience(resume_text):

    text = (resume_text or "").lower()

    internship_terms = [

        "internship completed",
        "interned at",
        "internship at",
        "intern as",
        "interned with"
    ]

    professional_terms = [

        "worked as",
        "employed at",
        "professional experience",
        "software engineer at",
        "developer at",
        "analyst at",
        "engineer at"
    ]

    academic_terms = [

        "academic project",
        "academic projects",
        "college project",
        "final year project",
        "mini project"
    ]

    found_internships = [

        term for term in internship_terms
        if term in text
    ]

    found_professional = [

        term for term in professional_terms
        if term in text
    ]

    found_academic = [

        term for term in academic_terms
        if term in text
    ]

    if found_professional:

        experience_type = "Professional Experience"
        has_experience = True

    elif found_internships:

        experience_type = "Internship Experience"
        has_experience = True

    elif found_academic:

        experience_type = "Academic Projects / Fresher"
        has_experience = False

    else:

        experience_type = "Fresher"
        has_experience = False

    return {

        "has_experience": has_experience,

        "experience_type": experience_type,

        "experience_indicators": (
            found_professional
            + found_internships
            + found_academic
        )
    }


# ==========================================================
# 11. EDUCATION ANALYSIS
# ==========================================================

def analyze_education(resume_text):

    text = (resume_text or "").lower()

    degree_patterns = {

        "B.Tech / B.E": [
            "b.tech",
            "btech",
            "b.e",
            "bachelor of technology",
            "bachelor of engineering"
        ],

        "B.Sc": [
            "b.sc",
            "bsc",
            "bachelor of science"
        ],

        "B.Com": [
            "b.com",
            "bcom",
            "bachelor of commerce"
        ],

        "BBA": [
            "bba",
            "bachelor of business administration"
        ],

        "BA": [
            "b.a",
            "bachelor of arts"
        ],

        "BCA": [
            "bca",
            "bachelor of computer applications"
        ],

        "MBA": [
            "mba",
            "master of business administration"
        ],

        "MCA": [
            "mca",
            "master of computer applications"
        ],

        "M.Tech / M.E": [
            "m.tech",
            "mtech",
            "master of technology",
            "master of engineering"
        ],

        "M.Sc": [
            "m.sc",
            "msc",
            "master of science"
        ],

        "M.Com": [
            "m.com",
            "mcom",
            "master of commerce"
        ]
    }

    detected_degrees = []

    for degree, terms in degree_patterns.items():

        if any(term in text for term in terms):

            detected_degrees.append(degree)

    return {

        "detected_degrees": detected_degrees,

        "education_found": bool(detected_degrees)
    }


# ==========================================================
# 12. ATS COMPATIBILITY SCORE
# ==========================================================

def calculate_ats_score(
    resume_text,
    skills,
    project_analysis,
    keyword_analysis,
    section_analysis,
    experience_analysis
):

    # Skills: 25 points

    skill_score = (
        min(len(skills) / 8, 1) * 25
    )

    # Projects: 25 points

    project_score = (
        min(
            project_analysis["project_count"] / 2,
            1
        ) * 25
    )

    if project_analysis["project_skills"]:

        project_score = min(
            25,
            project_score + 5
        )

    # Keywords: 20 points

    keyword_score = (

        len(keyword_analysis["found_keywords"])
        / max(len(IMPORTANT_KEYWORDS), 1)

    ) * 20

    # Experience: 15 points

    if experience_analysis["has_experience"]:

        experience_score = 15

    else:

        experience_score = 5

    # Resume structure: 15 points

    structure_score = (

        sum(section_analysis.values())
        / max(len(section_analysis), 1)

    ) * 15

    total = (

        skill_score
        + project_score
        + keyword_score
        + experience_score
        + structure_score

    )

    return {

        "ats_score": round(total),

        "skill_score": round(skill_score, 2),

        "project_score": round(project_score, 2),

        "keyword_score": round(keyword_score, 2),

        "experience_score": round(experience_score, 2),

        "structure_score": round(structure_score, 2)
    }


# ==========================================================
# 13. JOB ROLE MATCHING
# ==========================================================

def analyze_job_matches(
    resume_skills,
    resume_text="",
    project_skills=None
):

    student_skills = normalize_skills(resume_skills)

    project_skills = normalize_skills(
        project_skills or []
    )

    all_skills = list(dict.fromkeys(
        student_skills + project_skills
    ))

    text = (resume_text or "").lower()

    results = {}

    generic_roles = [

        "QA Engineer",
        "Automation Test Engineer",
        "Cybersecurity Analyst",
        "DevOps Engineer"
    ]

    for role, requirements in JOB_REQUIREMENTS.items():

        required_skills = requirements["skills"]

        required_keywords = requirements["keywords"]

        matching_skills = [

            skill for skill in required_skills
            if skill in all_skills
        ]

        missing_skills = [

            skill for skill in required_skills
            if skill not in all_skills
        ]

        matching_keywords = [

            keyword for keyword in required_keywords
            if keyword in text
        ]

        missing_keywords = [

            keyword for keyword in required_keywords
            if keyword not in text
        ]

        skill_percentage = (

            len(matching_skills)
            / len(required_skills)

        ) * 100 if required_skills else 0

        keyword_percentage = (

            len(matching_keywords)
            / len(required_keywords)

        ) * 100 if required_keywords else 0

        match_percentage = (

            skill_percentage * 0.70
            + keyword_percentage * 0.30

        )

        if role in generic_roles and not matching_keywords:

            match_percentage = min(
                match_percentage,
                40
            )

        results[role] = {

            "matching_skills": matching_skills,

            "missing_skills": missing_skills,

            "matching_keywords": matching_keywords,

            "missing_keywords": missing_keywords,

            "match_percentage": round(
                match_percentage,
                2
            )
        }

    return results


# ==========================================================
# 14. RECOMMEND JOB ROLES
# ==========================================================

def recommend_jobs(job_matches):

    recommendations = []

    for role, details in job_matches.items():

        percentage = details["match_percentage"]

        if percentage >= 25:

            recommendations.append({

                "job_role": role,

                "match_percentage": percentage

            })

    recommendations.sort(

        key=lambda item: item["match_percentage"],

        reverse=True

    )

    return recommendations


# ==========================================================
# 15. SKILL GAP IDENTIFICATION & IMPROVEMENT SUGGESTIONS
# ==========================================================

SKILL_LEARNING_SUGGESTIONS = {

    "python": "Learn Python fundamentals, functions, OOP and practical coding.",
    "sql": "Practise SQL queries, joins, subqueries and database management.",
    "oops": "Learn classes, objects, inheritance, polymorphism and encapsulation.",
    "git": "Practise Git commands, branching, merging and GitHub.",
    "django": "Learn Django models, views, templates and REST APIs.",
    "flask": "Learn Flask routing, templates, forms and API development.",
    "java": "Learn Java fundamentals, OOP, collections and exception handling.",
    "html": "Learn HTML elements, forms, tables and semantic structure.",
    "css": "Practise CSS selectors, Flexbox, Grid and responsive design.",
    "javascript": "Learn JavaScript fundamentals, DOM and event handling.",
    "pandas": "Practise data cleaning, filtering and data manipulation using Pandas.",
    "numpy": "Learn arrays, indexing and numerical operations using NumPy.",
    "statistics": "Study probability, descriptive statistics and hypothesis testing.",
    "power bi": "Learn Power BI dashboards, DAX and data visualization.",
    "scikit-learn": "Practise preprocessing, model training and model evaluation.",
    "tensorflow": "Learn neural networks and model development using TensorFlow.",
    "pytorch": "Practise tensors, neural networks and model training using PyTorch.",
    "machine learning": "Study supervised learning, unsupervised learning and model evaluation.",
    "deep learning": "Learn neural networks, CNNs and RNNs.",
    "opencv": "Learn image processing and computer vision fundamentals.",
    "linux": "Practise Linux commands, file management and shell basics.",
    "docker": "Learn containers, Dockerfiles and image management.",
    "kubernetes": "Study containers, pods and deployment fundamentals.",
    "aws": "Learn AWS core services, cloud deployment and storage.",
    "azure": "Study Azure cloud services and deployment.",
    "networking": "Learn network protocols, IP addressing and network fundamentals.",
    "selenium": "Practise browser automation and automated test scripts.",
    "pytest": "Learn test functions, fixtures and automated testing.",
    "c": "Practise C programming, pointers, arrays and functions.",
    "c++": "Learn C++ OOP, STL and problem-solving.",
    "arduino": "Practise Arduino programming, sensors and hardware integration.",
    "raspberry pi": "Learn Raspberry Pi setup, GPIO and hardware projects.",
    "communication": "Improve verbal communication, written communication and presentation skills.",
    "sales": "Learn sales techniques, customer handling and product presentation.",
    "negotiation": "Practise negotiation techniques and professional communication.",
    "crm": "Learn customer relationship management and CRM tools.",
    "marketing": "Study marketing fundamentals and marketing strategies.",
    "digital marketing": "Learn digital campaigns, online advertising and analytics.",
    "market research": "Practise market analysis, surveys and competitor research.",
    "seo": "Learn keyword research, on-page SEO and search optimization.",
    "sem": "Study search engine marketing and paid advertising.",
    "social media marketing": "Learn social media planning and campaign management.",
    "content writing": "Practise professional writing, research and content creation.",
    "human resources": "Learn HR operations, employee management and recruitment basics.",
    "recruitment": "Study candidate screening and recruitment processes.",
    "interviewing": "Practise interview planning and candidate evaluation.",
    "accounting": "Learn accounting principles and financial transactions.",
    "tally": "Practise accounting entries and reports using Tally.",
    "bookkeeping": "Learn financial record keeping and transaction management.",
    "financial reporting": "Study financial statements and reporting.",
    "finance": "Learn financial management and budgeting.",
    "financial analysis": "Practise financial data analysis and interpretation.",
    "operations management": "Study workflow planning and process improvement.",
    "customer service": "Practise customer handling and complaint resolution.",
    "problem solving": "Improve analytical thinking through practical problems.",
    "teamwork": "Practise collaboration and group projects.",
    "leadership": "Develop decision-making and team coordination skills.",
    "creativity": "Practise creative thinking and solution development.",
    "interpersonal skills": "Improve professional interaction and relationship-building.",
    "time management": "Practise task planning and prioritization.",
    "ms office": "Learn Word, Excel and PowerPoint."
}


HIGH_PRIORITY_SKILLS = [

    "python",
    "java",
    "sql",
    "c",
    "c++",
    "machine learning",
    "communication",
    "accounting",
    "excel"

]


def get_skill_priority(skill):

    skill = skill.lower().strip()

    if skill in HIGH_PRIORITY_SKILLS:

        return "High"

    return "Medium"


def analyze_skill_gap(job_role, student_skills):

    if job_role not in JOB_REQUIREMENTS:

        return None

    # Normalize student skills

    student_skills = normalize_skills(
        student_skills
    )

    # Get required skills for selected role

    required_skills = JOB_REQUIREMENTS[job_role]["skills"]

    # Find matching skills

    matching_skills = [

        skill for skill in required_skills
        if skill in student_skills

    ]

    # Find missing skills

    missing_skills = [

        skill for skill in required_skills
        if skill not in student_skills

    ]

    total_required = len(required_skills)

    total_missing = len(missing_skills)

    if total_required:

        skill_gap_percentage = (

            total_missing / total_required

        ) * 100

        skill_match_percentage = (

            len(matching_skills) / total_required

        ) * 100

    else:

        skill_gap_percentage = 0

        skill_match_percentage = 0

    # Generate learning suggestions

    improvement_suggestions = []

    for skill in missing_skills:

        improvement_suggestions.append({

            "skill": skill,

            "priority": get_skill_priority(skill),

            "suggestion": SKILL_LEARNING_SUGGESTIONS.get(

                skill,

                f"Study {skill} fundamentals and practise with a small project."

            )

        })

    # Sort high-priority skills first

    priority_order = {

        "High": 1,

        "Medium": 2,

        "Low": 3

    }

    improvement_suggestions.sort(

        key=lambda item: priority_order[item["priority"]]

    )

    # Learning roadmap

    learning_roadmap = [

        item["skill"]

        for item in improvement_suggestions

    ]

    return {

        "job_role": job_role,

        "total_required_skills": total_required,

        "matching_skills": matching_skills,

        "missing_skills": missing_skills,

        "total_matching_skills": len(matching_skills),

        "total_missing_skills": total_missing,

        "skill_match_percentage": round(

            skill_match_percentage,
            2

        ),

        "skill_gap_percentage": round(

            skill_gap_percentage,
            2

        ),

        "improvement_suggestions": improvement_suggestions,

        "learning_roadmap": learning_roadmap

    }


# ==========================================================
# 16. COMPLETE RESUME ANALYSIS
# ==========================================================

def analyze_resume(
    resume_text,
    entered_skills=""
):

    resume_text = resume_text or ""

    # Extract skills from uploaded resume

    extracted_skills = extract_skills(
        resume_text
    )

    # Get manually entered additional skills

    manual_skills = normalize_skills(
        entered_skills
    )

    # Combine manual and extracted skills

    combined_skills = list(dict.fromkeys(

        manual_skills + extracted_skills

    ))

    # Project analysis

    project_analysis = analyze_projects(
        resume_text
    )

    # Keyword analysis

    keyword_analysis = analyze_keywords(
        resume_text
    )

    # Section analysis

    section_analysis = analyze_resume_sections(
        resume_text
    )

    # Experience analysis

    experience_analysis = analyze_experience(
        resume_text
    )

    # Education analysis

    education_analysis = analyze_education(
        resume_text
    )

    # ATS score

    ats_details = calculate_ats_score(

        resume_text,

        extracted_skills,

        project_analysis,

        keyword_analysis,

        section_analysis,

        experience_analysis

    )

    # Match roles using combined skills

    job_matches = analyze_job_matches(

        combined_skills,

        resume_text,

        project_analysis["project_skills"]

    )

    # Generate job recommendations

    recommendations = recommend_jobs(
        job_matches
    )

    # ------------------------------------------------------
    # NEW: SKILL GAP ANALYSIS FOR ALL 34 JOB ROLES
    # ------------------------------------------------------

    all_student_skills = list(dict.fromkeys(

        combined_skills
        + project_analysis["project_skills"]

    ))

    skill_gap_analysis = {}

    for role in JOB_REQUIREMENTS:

        skill_gap_analysis[role] = analyze_skill_gap(

            role,

            all_student_skills

        )

    # ------------------------------------------------------
    # RETURN COMPLETE ANALYSIS
    # ------------------------------------------------------

    return {

        "extracted_skills": extracted_skills,

        "manual_skills": manual_skills,

        "all_skills": combined_skills,

        "job_matches": job_matches,

        "recommendations": recommendations,

        "projects": project_analysis,

        "keywords": keyword_analysis,

        "sections": section_analysis,

        "experience": experience_analysis,

        "education": education_analysis,

        "ats_details": ats_details,

        # NEW FEATURE

        "skill_gap_analysis": skill_gap_analysis

    }
