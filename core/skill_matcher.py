
def clean_skills(text):
    skills = text.split(",")
    clean_list = []

    for skill in skills:
        skill = skill.strip().lower()

        if skill and skill not in clean_list:
            clean_list.append(skill)

    return clean_list


def analyze_skills(cv_skills, job_skills):
    matched_skills = []
    missing_skills = []

    for skill in job_skills:
        if skill in cv_skills:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    return matched_skills, missing_skills


def calculate_score(matched_skills, job_skills):
    if len(job_skills) == 0:
        return 0

    return len(matched_skills) / len(job_skills) * 100


def get_match_level(score):
    if score >= 80:
        return "Excellent Match"
    elif score >= 60:
        return "Good Match"
    elif score >= 40:
        return "Average Match"
    else:
        return "Low Match"
