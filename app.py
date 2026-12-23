
def get_skills(message):
    user_input = input(message)

    skills = user_input.split(",")

    clean_skills = []

    for skill in skills:
        skill = skill.strip().lower()

        if skill and skill not in clean_skills:
            clean_skills.append(skill)

    return clean_skills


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

    score = len(matched_skills) / len(job_skills) * 100

    return score


def get_match_level(score):
    if score >= 80:
        return "Excellent Match"
    elif score >= 60:
        return "Good Match"
    elif score >= 40:
        return "Average Match"
    else:
        return "Low Match"


def main():
    print("==============================")
    print("       CAREERMATCH AI")
    print("==============================")

    name = input("Enter your name: ")

    cv_skills = get_skills(
        "Enter your CV skills (comma separated): "
    )

    job_skills = get_skills(
        "Enter required job skills: "
    )

    if not job_skills:
        print("Please enter at least one required skill.")
        return

    matched, missing = analyze_skills(
        cv_skills, job_skills
    )

    score = calculate_score(matched, job_skills)

    level = get_match_level(score)

    print("\n===== ANALYSIS RESULT =====")
    print(f"Candidate: {name}")
    print(f"Matching Skills: {', '.join(matched) or 'None'}")
    print(f"Missing Skills: {', '.join(missing) or 'None'}")
    print(f"Match Score: {score:.2f}%")
    print(f"Match Level: {level}")


if __name__ == "__main__":
    main()
