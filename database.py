
import sqlite3
import hashlib
import secrets
import json

DB_NAME = "career_data.db"


# DATABASE CONNECTION
def get_connection():
    return sqlite3.connect(DB_NAME, timeout=10)


# PASSWORD SECURITY
def hash_password(password):
    salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        310000
    )

    return salt.hex() + "$" + password_hash.hex()


def verify_password(password, stored_hash):
    try:
        salt_hex, original_hash = stored_hash.split("$")
        salt = bytes.fromhex(salt_hex)

        new_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            310000
        )

        return secrets.compare_digest(
            new_hash.hex(),
            original_hash
        )

    except (ValueError, AttributeError):
        return False


# CREATE STUDENT TABLE
def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                skills TEXT,
                cgpa REAL
            )
        """)

        new_columns = {
            "email": "TEXT",
            "college": "TEXT",
            "qualification": "TEXT",
            "resume_name": "TEXT",
            "resume_data": "BLOB",
            "password_hash": "TEXT"
        }

        cursor.execute("PRAGMA table_info(students)")

        existing_columns = {
            row[1] for row in cursor.fetchall()
        }

        for column, datatype in new_columns.items():
            if column not in existing_columns:
                cursor.execute(
                    f"ALTER TABLE students ADD COLUMN {column} {datatype}"
                )

        conn.commit()

    finally:
        conn.close()


# CREATE ASSESSMENT RESULTS TABLE
def create_results_table():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS student_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                resume_score REAL DEFAULT 0,
                hr_score REAL DEFAULT 0,
                mock_score REAL DEFAULT 0,
                final_test_score REAL DEFAULT 0,
                overall_score REAL DEFAULT 0,
                FOREIGN KEY (student_id) REFERENCES students(id)
            )
        """)

        conn.commit()

    finally:
        conn.close()


# CREATE RESUME ANALYSIS TABLE
def create_resume_analysis_table():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS resume_analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL UNIQUE,
                resume_name TEXT,
                extracted_skills TEXT,
                qualification_summary TEXT,
                recommended_jobs TEXT,
                job_matches TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (student_id) REFERENCES students(id)
            )
        """)

        conn.commit()

    finally:
        conn.close()


# REGISTER STUDENT
def register_student(
    name,
    email,
    college,
    qualification,
    skills,
    cgpa,
    password,
    resume_name,
    resume_data
):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        email = email.strip().lower()

        cursor.execute(
            "SELECT id FROM students WHERE email = ?",
            (email,)
        )

        if cursor.fetchone():
            return False

        password_hash = hash_password(password)

        cursor.execute("""
            INSERT INTO students (
                name,
                email,
                college,
                qualification,
                skills,
                cgpa,
                password_hash,
                resume_name,
                resume_data
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            name.strip(),
            email,
            college.strip(),
            qualification,
            skills,
            cgpa,
            password_hash,
            resume_name,
            resume_data
        ))

        conn.commit()
        return True

    finally:
        conn.close()


# STUDENT LOGIN
def authenticate_student(email, password):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT id, name, email, password_hash
            FROM students
            WHERE email = ?
        """, (email.strip().lower(),))

        student = cursor.fetchone()

        if not student:
            return None

        if not verify_password(password, student[3]):
            return None

        return {
            "id": student[0],
            "name": student[1],
            "email": student[2]
        }

    finally:
        conn.close()


# GET STUDENT PROFILE
def get_student_by_id(student_id):
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT
                id, name, email, college,
                qualification, skills, cgpa
            FROM students
            WHERE id = ?
        """, (student_id,))

        student = cursor.fetchone()

        return dict(student) if student else None

    finally:
        conn.close()


# GET STORED RESUME
def get_student_resume(student_id):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT resume_name, resume_data
            FROM students
            WHERE id = ?
        """, (student_id,))

        result = cursor.fetchone()

        if not result:
            return None

        return {
            "resume_name": result[0],
            "resume_data": result[1]
        }

    finally:
        conn.close()


# SAVE RESUME ANALYSIS
def save_resume_analysis(
    student_id,
    resume_name,
    extracted_skills,
    qualification_summary,
    recommended_jobs,
    job_matches
):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO resume_analyses (
                student_id,
                resume_name,
                extracted_skills,
                qualification_summary,
                recommended_jobs,
                job_matches
            )
            VALUES (?, ?, ?, ?, ?, ?)

            ON CONFLICT(student_id)
            DO UPDATE SET
                resume_name = excluded.resume_name,
                extracted_skills = excluded.extracted_skills,
                qualification_summary = excluded.qualification_summary,
                recommended_jobs = excluded.recommended_jobs,
                job_matches = excluded.job_matches,
                created_at = CURRENT_TIMESTAMP
        """, (
            student_id,
            resume_name,
            json.dumps(extracted_skills),
            qualification_summary,
            json.dumps(recommended_jobs),
            json.dumps(job_matches)
        ))

        conn.commit()

    finally:
        conn.close()


# GET RESUME ANALYSIS
def get_resume_analysis(student_id):
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT *
            FROM resume_analyses
            WHERE student_id = ?
        """, (student_id,))

        result = cursor.fetchone()

        if not result:
            return None

        data = dict(result)

        data["extracted_skills"] = json.loads(
            data["extracted_skills"] or "[]"
        )

        data["recommended_jobs"] = json.loads(
            data["recommended_jobs"] or "[]"
        )

        data["job_matches"] = json.loads(
            data["job_matches"] or "{}"
        )

        return data

    finally:
        conn.close()


# GET ALL STUDENT RESULTS FOR ADMIN
def get_all_student_results():
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT
                s.id,
                s.name,
                s.email,
                r.resume_score,
                r.hr_score,
                r.mock_score,
                r.final_test_score,
                r.overall_score
            FROM students s
            LEFT JOIN student_results r
                ON s.id = r.student_id
            ORDER BY s.id
        """)

        return [dict(row) for row in cursor.fetchall()]

    finally:
        conn.close()


# SAVE STUDENT ASSESSMENT SCORES
def save_student_result(
    student_id,
    resume_score=None,
    hr_score=None,
    mock_score=None,
    final_test_score=None
):
    scores = {
        "resume_score": resume_score,
        "hr_score": hr_score,
        "mock_score": mock_score,
        "final_test_score": final_test_score
    }

    submitted_scores = [
        score for score in scores.values()
        if score is not None
    ]

    if not submitted_scores:
        raise ValueError("Provide at least one assessment score.")

    for score in submitted_scores:
        if (
            isinstance(score, bool)
            or not isinstance(score, (int, float))
            or not 0 <= score <= 100
        ):
            raise ValueError("Scores must be between 0 and 100.")

    overall_score = sum(submitted_scores) / len(submitted_scores)

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO student_results (
                student_id,
                resume_score,
                hr_score,
                mock_score,
                final_test_score,
                overall_score
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            student_id,
            resume_score if resume_score is not None else 0,
            hr_score if hr_score is not None else 0,
            mock_score if mock_score is not None else 0,
            final_test_score if final_test_score is not None else 0,
            overall_score
        ))

        conn.commit()

    finally:
        conn.close()


# CREATE INTERVIEW RESULTS TABLE
def create_interview_results_table():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS interview_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                job_role TEXT,
                category TEXT,
                questions TEXT,
                answers TEXT,
                individual_scores TEXT,
                feedback TEXT,
                total_score REAL DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (student_id) REFERENCES students(id)
            )
        """)

        conn.commit()

    finally:
        conn.close()


# SAVE INTERVIEW RESULTS
def save_interview_result(
    student_id,
    job_role,
    category,
    questions,
    answers,
    individual_scores,
    feedback,
    total_score
):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO interview_results (
                student_id,
                job_role,
                category,
                questions,
                answers,
                individual_scores,
                feedback,
                total_score
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            student_id,
            job_role,
            category,
            json.dumps(questions),
            json.dumps(answers),
            json.dumps(individual_scores),
            json.dumps(feedback),
            total_score
        ))

        conn.commit()
        return cursor.lastrowid

    finally:
        conn.close()


# GET STUDENT INTERVIEW HISTORY
def get_student_interview_results(student_id):
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT *
            FROM interview_results
            WHERE student_id = ?
            ORDER BY created_at DESC
        """, (student_id,))

        results = []

        for row in cursor.fetchall():
            data = dict(row)

            data["questions"] = json.loads(
                data["questions"] or "[]"
            )
            data["answers"] = json.loads(
                data["answers"] or "[]"
            )
            data["individual_scores"] = json.loads(
                data["individual_scores"] or "[]"
            )
            data["feedback"] = json.loads(
                data["feedback"] or "[]"
            )

            results.append(data)

        return results

    finally:
        conn.close()


# GET ALL INTERVIEW RESULTS FOR ADMIN
def get_all_interview_results():
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT
                ir.id,
                ir.student_id,
                s.name,
                s.email,
                ir.job_role,
                ir.category,
                ir.total_score,
                ir.created_at
            FROM interview_results ir
            JOIN students s
                ON ir.student_id = s.id
            ORDER BY ir.created_at DESC
        """)

        return [dict(row) for row in cursor.fetchall()]

    finally:
        conn.close()


# ==========================================
# QUESTION HISTORY TABLE
# ==========================================

def create_question_history_table():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS used_interview_questions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                job_role TEXT NOT NULL,
                category TEXT NOT NULL,
                question_id TEXT NOT NULL,
                used_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                UNIQUE (
                    student_id,
                    job_role,
                    category,
                    question_id
                ),

                FOREIGN KEY (student_id)
                    REFERENCES students(id)
            )
        """)

        conn.commit()

    finally:
        conn.close()


# GET QUESTIONS ALREADY USED BY THIS STUDENT
def get_used_interview_question_ids(
    student_id,
    job_role,
    category
):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT question_id
            FROM used_interview_questions
            WHERE student_id = ?
            AND job_role = ?
            AND category = ?
        """, (student_id, job_role, category))

        return {row[0] for row in cursor.fetchall()}

    finally:
        conn.close()


# SAVE QUESTIONS AS USED
def save_used_interview_questions(
    student_id,
    job_role,
    category,
    question_ids
):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        for question_id in question_ids:
            cursor.execute("""
                INSERT OR IGNORE INTO used_interview_questions (
                    student_id,
                    job_role,
                    category,
                    question_id
                )
                VALUES (?, ?, ?, ?)
            """, (
                student_id,
                job_role,
                category,
                str(question_id)
            ))

        conn.commit()

    finally:
        conn.close()


# INITIALIZE DATABASE TABLES
create_table()
create_results_table()
create_resume_analysis_table()
create_interview_results_table()
create_question_history_table()

print("Database and all tables created successfully!")
