# AI-Powered Career & Placement Assistant

A Streamlit project that lets students register, upload a PDF resume, review extracted skills and role matches, and practice interview questions. Administrators can review registered students, download resumes, and view recorded mock interview ratings.

## Requirements

- Python 3.10 or newer
- Packages listed in `requirements.txt`

## Run locally

1. Open a terminal in this project folder.
2. Install dependencies: `python -m pip install -r requirements.txt`.
3. Start the student app: `streamlit run streamlit_app.py`.
4. Register using a test email and a text-based PDF resume, then sign in to access interview practice and skill gap analysis.

The SQLite database is created as `career_data.db` in the working directory. Do not commit database files because they can contain student information.

## Admin login setup

Create `.streamlit/secrets.toml` based on `.streamlit/secrets.toml.example` and set your own admin username and a strong password. This file is ignored by Git. The admin page is available from the student dashboard and asks for these credentials.

## Features

- Student registration and login with salted PBKDF2 password hashes.
- PDF text extraction and rule-based skill identification.
- Skill overlap matching against the roles and requirements in `job_matching.py`.
- Prewritten technical and HR interview practice questions, mock interview answers, and student self-rating saved for admin review.
- Rule-based skill gap checklist.
- Admin list, resume downloads, and assessment results.

Resume matching and question sets are rule-based in this version; they do not call an LLM or compare against live job descriptions.

## Before public deployment

Configure admin secrets in the hosting provider, confirm that persistent storage is enabled for the SQLite database (or move to a managed database), and test the deployed app using test accounts only. Do not upload real student resumes to a public demo without appropriate consent and access controls.
