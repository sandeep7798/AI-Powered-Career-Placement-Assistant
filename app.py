print("===== CAREER PLACEMENT ASSISTANT =====")

skills = input("Enter your skills: ")

skill_list = [
    skill.strip().lower()
    for skill in skills.split(",")
]

recommended_careers = []
if "python" in skill_list and "machine learning" in skill_list:
    recommended_careers.append("Machine Learning Engineer")

if "python" in skill_list and "sql" in skill_list:
    recommended_careers.append("Data Analyst")

if "java" in skill_list:
    recommended_careers.append("Java Developer")

if "html" in skill_list:
    recommended_careers.append("Web Developer")

if "excel" in skill_list:
    recommended_careers.append("Data Entry / Excel Executive")

print("\n===== CAREER RECOMMENDATIONS =====")

if recommended_careers:
    for career in recommended_careers:
        print("-", career)
else:
    print("No matching career found.")