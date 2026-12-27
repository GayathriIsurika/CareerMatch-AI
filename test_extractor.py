from core.skill_extractor import extract_skills

resume_text = """
I am a Software Engineering undergraduate.

I have experience in Python, Java, Flutter,
Firebase, MySQL, React.js and Git.

I have also worked with Natural Language Processing.
"""

job_description = """
We are looking for a Software Engineer Intern.

Required skills:
Python, React, Git, FastAPI, Docker and MySQL.
"""

resume_skills = extract_skills(resume_text)

job_skills = extract_skills(job_description)

print("Resume Skills:")
print(resume_skills)

print("\nJob Skills:")
print(job_skills)