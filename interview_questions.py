
# INTERVIEW QUESTIONS GENERATOR

INTERVIEW_QUESTIONS = {

    "Python Developer": {
        "Technical": [
            "What is Python?",
            "What are Python data types?",
            "What is the difference between list and tuple?",
            "What are Python functions?",
            "What is OOP in Python?",
            "Explain inheritance in Python.",
            "What is exception handling?",
            "What is a lambda function?",
            "What are Python decorators?",
            "What is the difference between == and is?"
        ],

        "HR": [
            "Tell me about yourself.",
            "Why do you want to become a Python Developer?",
            "What are your strengths and weaknesses?",
            "Why should we hire you?"
        ]
    },

    "Data Analyst": {
        "Technical": [
            "What is Data Analysis?",
            "What is SQL?",
            "What is the difference between WHERE and HAVING?",
            "What is a Primary Key?",
            "What is Pandas in Python?",
            "What is NumPy?",
            "What is data visualization?",
            "What is the difference between INNER JOIN and LEFT JOIN?",
            "What is data cleaning?",
            "What is Power BI?"
        ],

        "HR": [
            "Tell me about yourself.",
            "Why are you interested in Data Analytics?",
            "How do you solve problems?",
            "Why should we hire you?"
        ]
    },

    "Machine Learning Engineer": {
        "Technical": [
            "What is Machine Learning?",
            "Explain supervised learning.",
            "Explain unsupervised learning.",
            "What is reinforcement learning?",
            "What is overfitting?",
            "What is underfitting?",
            "What is a training dataset?",
            "What is a testing dataset?",
            "What is a confusion matrix?",
            "What is model accuracy?"
        ],

        "HR": [
            "Tell me about yourself.",
            "Why did you choose Machine Learning?",
            "What is your favourite AI project?",
            "What are your career goals?"
        ]
    },

    "Web Developer": {
        "Technical": [
            "What is HTML?",
            "What is CSS?",
            "What is JavaScript?",
            "What is responsive web design?",
            "What is frontend development?",
            "What is backend development?",
            "What is Flask?",
            "What is Django?",
            "What is an API?",
            "What is a database?"
        ],

        "HR": [
            "Tell me about yourself.",
            "Why do you want to become a Web Developer?",
            "Describe your project experience.",
            "Where do you see yourself in five years?"
        ]
    }
}


def get_interview_questions(role, category="Technical"):

    role_questions = INTERVIEW_QUESTIONS.get(role, {})

    questions = role_questions.get(category, [])

    return questions
