
# ==========================================================
# AI-POWERED CAREER & PLACEMENT ASSISTANT
# INTERVIEW QUESTIONS GENERATOR
# ==========================================================


# ==========================================================
# 1. COMMON HR QUESTIONS
# ==========================================================

COMMON_HR_QUESTIONS = [
    "Tell me about yourself.",
    "What are your strengths and weaknesses?",
    "Why should we hire you?",
    "What are your career goals?",
    "Where do you see yourself in five years?",
    "How do you handle challenges and difficult situations?",
    "Describe a situation where you worked in a team.",
    "How do you manage your time and priorities?",
    "Why do you want to work with our company?",
    "How do you handle feedback and criticism?",
    "Describe a project you completed successfully.",
    "What motivates you to learn new skills?",
    "How do you handle deadlines?",
    "Are you comfortable learning new technologies?",
    "What makes you suitable for this job role?"
]


# ==========================================================
# 2. TECHNICAL QUESTIONS FOR ALL 34 JOB ROLES
# ==========================================================

TECHNICAL_QUESTIONS = {

    # 1. PYTHON DEVELOPER
    "Python Developer": [
        "What is Python?",
        "What are Python data types?",
        "What is the difference between list and tuple?",
        "What are Python functions?",
        "What is OOP in Python?",
        "Explain inheritance in Python.",
        "What is exception handling?",
        "What is a lambda function?",
        "What are Python decorators?",
        "What is the difference between == and is?",
        "What is the difference between a dictionary and a set?",
        "What are Python modules and packages?",
        "What is list comprehension?",
        "What is the difference between shallow copy and deep copy?",
        "What is the purpose of virtual environments in Python?"
    ],

    # 2. JAVA DEVELOPER
    "Java Developer": [
        "What is Java?",
        "What are the main features of Java?",
        "What is JVM?",
        "What is the difference between JDK, JRE and JVM?",
        "What is object-oriented programming?",
        "What is inheritance in Java?",
        "What is polymorphism?",
        "What is encapsulation?",
        "What is abstraction?",
        "What is the difference between method overloading and overriding?",
        "What is an interface in Java?",
        "What is exception handling in Java?",
        "What is the difference between ArrayList and LinkedList?",
        "What is JDBC?",
        "What is Spring Boot?"
    ],

    # 3. DATA ANALYST
    "Data Analyst": [
        "What is Data Analysis?",
        "What is SQL?",
        "What is the difference between WHERE and HAVING?",
        "What is a Primary Key?",
        "What is Pandas in Python?",
        "What is NumPy?",
        "What is data visualization?",
        "What is the difference between INNER JOIN and LEFT JOIN?",
        "What is data cleaning?",
        "What is Power BI?",
        "What is the difference between mean, median and mode?",
        "What is an Excel Pivot Table?",
        "What is a dashboard?",
        "What is exploratory data analysis?",
        "How do you handle missing values in a dataset?"
    ],

    # 4. DATA SCIENTIST
    "Data Scientist": [
        "What is Data Science?",
        "What is the difference between Data Science and Data Analytics?",
        "What is statistical analysis?",
        "What is probability?",
        "What is regression analysis?",
        "What is classification?",
        "What is feature engineering?",
        "What is exploratory data analysis?",
        "What is hypothesis testing?",
        "What is correlation?",
        "What is the difference between correlation and causation?",
        "What is cross-validation?",
        "What is data preprocessing?",
        "What is scikit-learn?",
        "How do you handle outliers in a dataset?"
    ],

    # 5. MACHINE LEARNING ENGINEER
    "Machine Learning Engineer": [
        "What is Machine Learning?",
        "Explain supervised learning.",
        "Explain unsupervised learning.",
        "What is reinforcement learning?",
        "What is overfitting?",
        "What is underfitting?",
        "What is a training dataset?",
        "What is a testing dataset?",
        "What is a confusion matrix?",
        "What is model accuracy?",
        "What is feature selection?",
        "What is cross-validation?",
        "What is the difference between classification and regression?",
        "What is gradient descent?",
        "What is hyperparameter tuning?"
    ],

    # 6. AI ENGINEER
    "AI Engineer": [
        "What is Artificial Intelligence?",
        "What is the difference between AI and Machine Learning?",
        "What is Deep Learning?",
        "What are neural networks?",
        "What is Generative AI?",
        "What is Natural Language Processing?",
        "What is Computer Vision?",
        "What is a large language model?",
        "What is prompt engineering?",
        "What is TensorFlow?",
        "What is PyTorch?",
        "What is an AI model?",
        "What is model training?",
        "What are the applications of AI?",
        "What are the limitations of Artificial Intelligence?"
    ],

    # 7. DEEP LEARNING ENGINEER
    "Deep Learning Engineer": [
        "What is Deep Learning?",
        "What is an artificial neural network?",
        "What is a neuron in a neural network?",
        "What is an activation function?",
        "What is a Convolutional Neural Network?",
        "What is a Recurrent Neural Network?",
        "What is backpropagation?",
        "What is gradient descent?",
        "What is an epoch in deep learning?",
        "What is a loss function?",
        "What is dropout?",
        "What is the vanishing gradient problem?",
        "What is batch normalization?",
        "What is TensorFlow?",
        "What is the difference between CNN and RNN?"
    ],

    # 8. NLP ENGINEER
    "NLP Engineer": [
        "What is Natural Language Processing?",
        "What is tokenization?",
        "What is stemming?",
        "What is lemmatization?",
        "What are stop words?",
        "What is sentiment analysis?",
        "What is text classification?",
        "What is a Bag of Words model?",
        "What is TF-IDF?",
        "What are word embeddings?",
        "What is a Transformer model?",
        "What is the difference between NLP and NLU?",
        "What is named entity recognition?",
        "What is BERT?",
        "What is the purpose of attention mechanisms?"
    ],

    # 9. COMPUTER VISION ENGINEER
    "Computer Vision Engineer": [
        "What is Computer Vision?",
        "What is image processing?",
        "What is image classification?",
        "What is object detection?",
        "What is image segmentation?",
        "What is OpenCV?",
        "What is image recognition?",
        "What is a convolutional neural network?",
        "What is image augmentation?",
        "What is feature extraction in images?",
        "What is an RGB image?",
        "What is the difference between grayscale and RGB images?",
        "What is YOLO?",
        "What is optical character recognition?",
        "What are the applications of Computer Vision?"
    ],

    # 10. DATA ENGINEER
    "Data Engineer": [
        "What is Data Engineering?",
        "What is ETL?",
        "What is a data pipeline?",
        "What is a data warehouse?",
        "What is a database?",
        "What is SQL?",
        "What is database normalization?",
        "What is the difference between SQL and NoSQL?",
        "What is data integration?",
        "What is batch processing?",
        "What is stream processing?",
        "What is Apache Spark?",
        "What is data migration?",
        "What is data quality?",
        "What is the purpose of indexing in databases?"
    ],

    # 11. BUSINESS INTELLIGENCE ANALYST
    "Business Intelligence Analyst": [
        "What is Business Intelligence?",
        "What is Power BI?",
        "What is a dashboard?",
        "What is data visualization?",
        "What is a KPI?",
        "What is the difference between a report and a dashboard?",
        "What is a Power BI data model?",
        "What is DAX?",
        "What is data warehousing?",
        "What is SQL?",
        "What is a Pivot Table?",
        "What is a business report?",
        "What is a slicer in Power BI?",
        "What is data transformation?",
        "How can data support business decisions?"
    ],

    # 12. WEB DEVELOPER
    "Web Developer": [
        "What is HTML?",
        "What is CSS?",
        "What is JavaScript?",
        "What is responsive web design?",
        "What is frontend development?",
        "What is backend development?",
        "What is Flask?",
        "What is Django?",
        "What is an API?",
        "What is a database?",
        "What is the difference between HTTP and HTTPS?",
        "What is the DOM?",
        "What is the purpose of HTML semantic elements?",
        "What is website hosting?",
        "What is the difference between GET and POST?"
    ],

    # 13. FRONTEND DEVELOPER
    "Frontend Developer": [
        "What is frontend development?",
        "What is HTML?",
        "What is CSS?",
        "What is JavaScript?",
        "What is the DOM?",
        "What is responsive web design?",
        "What is CSS Flexbox?",
        "What is CSS Grid?",
        "What is React?",
        "What are React components?",
        "What are JavaScript promises?",
        "What is event handling in JavaScript?",
        "What is the difference between let, const and var?",
        "What is the purpose of media queries?",
        "What is the difference between local storage and session storage?"
    ],

    # 14. BACKEND DEVELOPER
    "Backend Developer": [
        "What is backend development?",
        "What is an API?",
        "What is REST API?",
        "What is Flask?",
        "What is Django?",
        "What is database management?",
        "What is authentication?",
        "What is authorization?",
        "What is server-side programming?",
        "What is SQL?",
        "What is the difference between GET and POST?",
        "What is JSON?",
        "What is API testing?",
        "What is database indexing?",
        "What is middleware?"
    ],

    # 15. FULL STACK DEVELOPER
    "Full Stack Developer": [
        "What is Full Stack Development?",
        "What is the difference between frontend and backend?",
        "What is HTML?",
        "What is CSS?",
        "What is JavaScript?",
        "What is React?",
        "What is Node.js?",
        "What is an API?",
        "What is REST API?",
        "What is SQL?",
        "What is database connectivity?",
        "What is responsive web design?",
        "What is authentication?",
        "What is Git?",
        "What is website deployment?"
    ],

    # 16. CLOUD ENGINEER
    "Cloud Engineer": [
        "What is Cloud Computing?",
        "What are the types of cloud computing?",
        "What is IaaS?",
        "What is PaaS?",
        "What is SaaS?",
        "What is AWS?",
        "What is Microsoft Azure?",
        "What is cloud storage?",
        "What is virtualization?",
        "What is a virtual machine?",
        "What is cloud deployment?",
        "What is load balancing?",
        "What is scalability in cloud computing?",
        "What is cloud security?",
        "What is the difference between public and private cloud?"
    ],

    # 17. DEVOPS ENGINEER
    "DevOps Engineer": [
        "What is DevOps?",
        "What is Continuous Integration?",
        "What is Continuous Deployment?",
        "What is CI/CD?",
        "What is Docker?",
        "What is Kubernetes?",
        "What is Git?",
        "What is version control?",
        "What is Jenkins?",
        "What is containerization?",
        "What is Linux?",
        "What is infrastructure as code?",
        "What is monitoring in DevOps?",
        "What is automated deployment?",
        "What is the difference between a container and a virtual machine?"
    ],

    # 18. CYBERSECURITY ANALYST
    "Cybersecurity Analyst": [
        "What is Cybersecurity?",
        "What is network security?",
        "What is a firewall?",
        "What is encryption?",
        "What is authentication?",
        "What is malware?",
        "What is phishing?",
        "What is vulnerability assessment?",
        "What is penetration testing?",
        "What is multi-factor authentication?",
        "What is an intrusion detection system?",
        "What is the difference between symmetric and asymmetric encryption?",
        "What is a VPN?",
        "What is data privacy?",
        "What is the CIA triad in cybersecurity?"
    ],

    # 19. QA ENGINEER
    "QA Engineer": [
        "What is Software Testing?",
        "What is Quality Assurance?",
        "What is the difference between QA and QC?",
        "What is manual testing?",
        "What is automation testing?",
        "What is a test case?",
        "What is a test plan?",
        "What is a bug?",
        "What is regression testing?",
        "What is smoke testing?",
        "What is functional testing?",
        "What is non-functional testing?",
        "What is unit testing?",
        "What is integration testing?",
        "What is the Software Testing Life Cycle?"
    ],

    # 20. AUTOMATION TEST ENGINEER
    "Automation Test Engineer": [
        "What is Automation Testing?",
        "What is Selenium?",
        "What is a test script?",
        "What is PyTest?",
        "What is the difference between manual and automation testing?",
        "What is a test automation framework?",
        "What is an assertion in testing?",
        "What is regression testing?",
        "What is a test suite?",
        "What is browser automation?",
        "What is an automation test report?",
        "What is data-driven testing?",
        "What is the Page Object Model?",
        "What is continuous testing?",
        "What are the advantages of automation testing?"
    ],

    # 21. BUSINESS ANALYST
    "Business Analyst": [
        "What is Business Analysis?",
        "What is a business requirement?",
        "What is requirement gathering?",
        "What is a stakeholder?",
        "What is a Business Requirements Document?",
        "What is a Functional Requirement?",
        "What is a Non-Functional Requirement?",
        "What is SWOT analysis?",
        "What is a use case?",
        "What is a process flow diagram?",
        "What is Agile methodology?",
        "What is gap analysis?",
        "What is a KPI?",
        "What is documentation in business analysis?",
        "What is the role of a Business Analyst in a project?"
    ],

    # 22. ROBOTICS ENGINEER
    "Robotics Engineer": [
        "What is Robotics?",
        "What are the main components of a robot?",
        "What is an actuator?",
        "What is a sensor in robotics?",
        "What is a control system?",
        "What is automation?",
        "What is an embedded system?",
        "What is Arduino?",
        "What is Raspberry Pi?",
        "What is robot kinematics?",
        "What is a robotic arm?",
        "What is the difference between open-loop and closed-loop control?",
        "What is motor control?",
        "What is the role of AI in robotics?",
        "What are the applications of robotics?"
    ],

    # 23. IoT DEVELOPER
    "IoT Developer": [
        "What is the Internet of Things?",
        "What is an IoT device?",
        "What is an IoT sensor?",
        "What is MQTT?",
        "What is Arduino?",
        "What is Raspberry Pi?",
        "What is an embedded system?",
        "What is cloud connectivity in IoT?",
        "What is IoT communication?",
        "What is a microcontroller?",
        "What is the difference between Wi-Fi and Bluetooth?",
        "What is real-time data monitoring?",
        "What is IoT security?",
        "What is a gateway in IoT?",
        "What are the applications of IoT?"
    ],

    # 24. BUSINESS DEVELOPMENT EXECUTIVE
    "Business Development Executive": [
        "What is business development?",
        "What are the responsibilities of a business development executive?",
        "What is lead generation?",
        "How do you identify potential customers?",
        "What is a sales funnel?",
        "How do you approach a new client?",
        "What is market research?",
        "How do you build customer relationships?",
        "What is a business proposal?",
        "How do you handle customer objections?",
        "What is competitor analysis?",
        "How do you identify business opportunities?",
        "What is a CRM system?",
        "How do you achieve business targets?",
        "How would you convince a potential client?"
    ],

    # 25. MARKETING EXECUTIVE
    "Marketing Executive": [
        "What is marketing?",
        "What are the 4Ps of marketing?",
        "What is market segmentation?",
        "What is a target audience?",
        "What is brand positioning?",
        "What is market research?",
        "What is consumer behaviour?",
        "What is product promotion?",
        "What is a marketing strategy?",
        "What is competitor analysis?",
        "What is customer retention?",
        "What is a marketing campaign?",
        "What is brand awareness?",
        "How do you measure marketing performance?",
        "How would you promote a new product?"
    ],

    # 26. DIGITAL MARKETING EXECUTIVE
    "Digital Marketing Executive": [
        "What is digital marketing?",
        "What is SEO?",
        "What is SEM?",
        "What is social media marketing?",
        "What is content marketing?",
        "What is email marketing?",
        "What is pay-per-click advertising?",
        "What are keywords in SEO?",
        "What is Google Analytics?",
        "What is organic traffic?",
        "What is a conversion rate?",
        "What is affiliate marketing?",
        "What is a digital marketing funnel?",
        "How do you measure campaign performance?",
        "How would you promote a business online?"
    ],

    # 27. HR EXECUTIVE
    "HR Executive": [
        "What is human resource management?",
        "What are the responsibilities of an HR executive?",
        "What is recruitment?",
        "What is employee onboarding?",
        "What is employee engagement?",
        "What is performance appraisal?",
        "What is training and development?",
        "What is workforce planning?",
        "What is an HR policy?",
        "What is employee retention?",
        "What is payroll management?",
        "What is an exit interview?",
        "What is conflict management?",
        "What is an applicant tracking system?",
        "How do you maintain employee records?"
    ],

    # 28. SALES EXECUTIVE
    "Sales Executive": [
        "What is sales management?",
        "What are the responsibilities of a sales executive?",
        "What is lead generation?",
        "What is cold calling?",
        "What is upselling?",
        "What is cross-selling?",
        "What is a sales target?",
        "What is customer relationship management?",
        "How do you handle customer objections?",
        "What is a sales pipeline?",
        "What is product knowledge?",
        "What is sales forecasting?",
        "How do you follow up with customers?",
        "What makes a successful salesperson?",
        "How would you convince a customer to buy a product?"
    ],

    # 29. ACCOUNTANT
    "Accountant": [
        "What is accounting?",
        "What are the three main financial statements?",
        "What is the difference between debit and credit?",
        "What is a journal entry?",
        "What is a ledger?",
        "What is a trial balance?",
        "What is a balance sheet?",
        "What is a profit and loss statement?",
        "What is depreciation?",
        "What are accounts payable and receivable?",
        "What is bank reconciliation?",
        "What is the difference between assets and liabilities?",
        "What is GST?",
        "What is Tally accounting software?",
        "What is bookkeeping?"
    ],

    # 30. FINANCE EXECUTIVE
    "Finance Executive": [
        "What is financial management?",
        "What is working capital?",
        "What is budgeting?",
        "What is financial planning?",
        "What is cash flow?",
        "What is an income statement?",
        "What is a balance sheet?",
        "What is financial analysis?",
        "What is the difference between profit and revenue?",
        "What is an investment?",
        "What is financial forecasting?",
        "What is the time value of money?",
        "What is a financial ratio?",
        "What is cost management?",
        "Why is financial reporting important?"
    ],

    # 31. OPERATIONS EXECUTIVE
    "Operations Executive": [
        "What is operations management?",
        "What are the responsibilities of an operations executive?",
        "What is supply chain management?",
        "What is inventory management?",
        "What is quality control?",
        "What is process improvement?",
        "What is workflow management?",
        "What is resource allocation?",
        "What is logistics management?",
        "What is productivity?",
        "What is an operational KPI?",
        "What is risk management?",
        "What is vendor management?",
        "How do you manage deadlines?",
        "How would you solve an operational problem?"
    ],

    # 32. CUSTOMER SUPPORT EXECUTIVE
    "Customer Support Executive": [
        "What is customer service?",
        "What are the responsibilities of a customer support executive?",
        "What is customer satisfaction?",
        "What is active listening?",
        "How do you handle customer complaints?",
        "What is customer relationship management?",
        "What is customer feedback?",
        "What is ticket management?",
        "What is escalation in customer support?",
        "What is first response time?",
        "How do you handle an angry customer?",
        "Why is communication important in customer support?",
        "What is customer retention?",
        "How do you prioritize support requests?",
        "How do you provide effective customer service?"
    ],

    # 33. MIS EXECUTIVE
    "MIS Executive": [
        "What is a Management Information System?",
        "What are the responsibilities of an MIS executive?",
        "What is Microsoft Excel?",
        "What is a spreadsheet?",
        "What are Excel formulas?",
        "What is a pivot table?",
        "What is VLOOKUP?",
        "What is data validation?",
        "What is data cleaning?",
        "What is a dashboard?",
        "What is data reporting?",
        "What is the difference between rows and columns?",
        "What is conditional formatting?",
        "Why is data accuracy important?",
        "How do you prepare a monthly MIS report?"
    ],

    # 34. RECRUITMENT EXECUTIVE
    "Recruitment Executive": [
        "What is recruitment?",
        "What are the stages of recruitment?",
        "What is talent acquisition?",
        "What is a job description?",
        "What is candidate sourcing?",
        "What is resume screening?",
        "What is an applicant tracking system?",
        "What is a technical interview?",
        "What is an HR interview?",
        "What is employee onboarding?",
        "What is a recruitment pipeline?",
        "How do you shortlist candidates?",
        "How do you schedule interviews?",
        "What is background verification?",
        "How do you communicate with candidates?"
    ]
}


# ==========================================================
# 3. BUILD COMPLETE INTERVIEW QUESTION DATABASE
# ==========================================================

INTERVIEW_QUESTIONS = {}

for role, technical_questions in TECHNICAL_QUESTIONS.items():

    INTERVIEW_QUESTIONS[role] = {
        "Technical": technical_questions.copy(),
        "HR": COMMON_HR_QUESTIONS.copy()
    }


# ==========================================================
# 4. GET INTERVIEW QUESTIONS
# ==========================================================

def get_interview_questions(role, category="Technical"):

    role_questions = INTERVIEW_QUESTIONS.get(role, {})

    questions = role_questions.get(category, [])

    return questions.copy()


# ==========================================================
# 5. GET AVAILABLE JOB ROLES
# ==========================================================

def get_available_job_roles():

    return list(INTERVIEW_QUESTIONS.keys())


# ==========================================================
# 6. GET QUESTION COUNT
# ==========================================================

def get_question_count(role, category="Technical"):

    questions = get_interview_questions(role, category)

    return len(questions)


# ==========================================================
# 7. GET INTERVIEW STATISTICS
# ==========================================================

def get_interview_statistics():

    statistics = {}

    for role, categories in INTERVIEW_QUESTIONS.items():

        statistics[role] = {
            "Technical": len(categories["Technical"]),
            "HR": len(categories["HR"])
        }

    return statistics


# ==========================================================
# 8. TEST INTERVIEW QUESTION DATABASE
# ==========================================================

if __name__ == "__main__":

    print("AI-POWERED CAREER & PLACEMENT ASSISTANT")
    print("INTERVIEW QUESTION DATABASE")
    print("=" * 50)

    print("Total Job Roles:", len(get_available_job_roles()))

    print("\nQuestion Counts:")

    for role, counts in get_interview_statistics().items():

        print(
            f"{role}: "
            f"Technical = {counts['Technical']}, "
            f"HR = {counts['HR']}"
        )

    print("\nInterview question database testing completed.")
