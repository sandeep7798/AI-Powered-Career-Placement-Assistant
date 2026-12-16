import sqlite3

def create_table():

    conn = sqlite3.connect("career_data.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            skills TEXT,
            cgpa REAL
        )
    """)

    # Add new columns to existing database
    cursor.execute("PRAGMA table_info(students)")
    columns = [row[1] for row in cursor.fetchall()]

    new_columns = {
        "email": "TEXT",
        "college": "TEXT",
        "qualification": "TEXT",
        "resume_name": "TEXT",
        "resume_data": "BLOB"
    }

    for column, datatype in new_columns.items():

        if column not in columns:
            cursor.execute(
                f"ALTER TABLE students ADD COLUMN {column} {datatype}"
            )

    conn.commit()
    conn.close()


def save_student(
    name, skills, cgpa,
    email="", college="",
    qualification="",
    resume_name=None,
    resume_data=None
):

    conn = sqlite3.connect("career_data.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM students WHERE email = ?",
        (email.strip().lower(),)
    )

    if cursor.fetchone():
        conn.close()
        return False

    cursor.execute("""
        INSERT INTO students
        (name, skills, cgpa, email, college,
         qualification, resume_name, resume_data)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        name.strip(),
        skills,
        cgpa,
        email.strip().lower(),
        college,
        qualification,
        resume_name,
        resume_data
    ))

    conn.commit()
    conn.close()

    return True
create_table()

print("Database created successfully!")