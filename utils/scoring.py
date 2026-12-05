
def calculate_match_score(resume_skills, job_skills):
    """Compare resume skills with job requirements."""

    resume_set = {skill.lower() for skill in resume_skills}

    matched_skills = [
        skill for skill in job_skills
        if skill.lower() in resume_set
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill.lower() not in resume_set
    ]

    if len(job_skills) == 0:
        score = 0
    else:
        score = (len(matched_skills) / len(job_skills)) * 100

    return {
        "score": round(score, 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }

def calculate_overall_score(keyword_score, semantic_score):

    overall_score = (
        keyword_score * 0.60
        + semantic_score * 0.40
    )

    return round(overall_score, 2)
