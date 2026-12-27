
import json
import re

from pathlib import Path


# Locate the project root
BASE_DIR = Path(__file__).resolve().parent.parent

SKILLS_FILE = BASE_DIR / "data" / "skills.json"


# Alternative names for common skills
SKILL_ALIASES = {
    "react.js": "react",
    "reactjs": "react",
    "nodejs": "node.js",
    "expressjs": "express.js",
    "nextjs": "next.js",
    "rest apis": "rest api",
    "natural language processing": "nlp",
    "object oriented programming": "oop",
    "object-oriented programming": "oop",
    "scikit learn": "scikit-learn",
    "sklearn": "scikit-learn"
}


def normalize_text(text):
    """
    Convert text to lowercase and normalize whitespace.
    """

    text = text.lower()

    text = re.sub(r"\s+", " ", text)

    return text.strip()


def load_skills():
    """
    Load technical skills from the JSON dataset.
    """

    with open(
        SKILLS_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        skills_data = json.load(file)

    all_skills = set()

    for category in skills_data.values():

        for skill in category:

            all_skills.add(skill.lower())

    # Include alternative skill names
    all_skills.update(SKILL_ALIASES.keys())

    return all_skills


def canonical_skill(skill):
    """
    Convert alternative names to one standard name.
    """

    skill = normalize_text(skill)

    return SKILL_ALIASES.get(skill, skill)


def extract_skills(text):
    """
    Identify known technical skills in text.
    """

    clean_text = normalize_text(text)

    known_skills = load_skills()

    detected_skills = set()

    for skill in known_skills:

        pattern = (
            r"(?<![\w+#])"
            + re.escape(skill)
            + r"(?![\w+#])"
        )

        if re.search(pattern, clean_text):

            detected_skills.add(
                canonical_skill(skill)
            )

    return sorted(detected_skills)
