
from utils.parser import extract_text_from_pdf
from utils.skills import extract_skills
from utils.scoring import calculate_match_score

# Read resume
pdf_path = "Shakshi Singh – Resume.pdf"
resume_text = extract_text_from_pdf(pdf_path)

# Extract resume skills
resume_skills = extract_skills(resume_text)

# Sample job description
job_description = """
We are looking for a Junior AI Engineer.

Required skills:
Python, SQL, Machine Learning, Deep Learning,
NLP, Generative AI, LangChain, TensorFlow,
PyTorch, Docker, AWS, FastAPI
"""

# Extract required job skills
job_skills = extract_skills(job_description)

# Calculate matching score
result = calculate_match_score(resume_skills, job_skills)

print("\n========== RESUME JOB MATCHING ==========")
print("\nMatch Score:", result["score"], "%")

print("\nMatching Skills:")
for skill in result["matched_skills"]:
    print("-", skill)

print("\nMissing Skills:")
for skill in result["missing_skills"]:
    print("-", skill)
