
import re


def load_skills():
    """Load skills from the skills list file."""

    with open("data/skills_list.txt", "r", encoding="utf-8") as file:
        skills = [line.strip() for line in file if line.strip()]

    return skills


def extract_skills(resume_text):
    """Find skills mentioned in resume text."""

    skills = load_skills()
    found_skills = []

    for skill in skills:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, resume_text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills
