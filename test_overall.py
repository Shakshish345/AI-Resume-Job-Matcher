
from utils.parser import extract_text_from_pdf
from utils.skills import extract_skills
from utils.scoring import (
    calculate_match_score,
    calculate_overall_score
)
from utils.semantic import calculate_semantic_similarity

# Read resume
pdf_path = "Shakshi Singh – Resume.pdf"
resume_text = extract_text_from_pdf(pdf_path)

# Sample job description
job_description = """
We are looking for a Junior AI Engineer.

Responsibilities:
Build AI applications, develop machine learning models,
work with Generative AI, LLMs, RAG pipelines,
Python, NLP, LangChain and deep learning.
Develop APIs and deploy AI applications.

Required skills:
Python, SQL, Machine Learning, Deep Learning,
NLP, Generative AI, LangChain, TensorFlow,
PyTorch, Docker, AWS, FastAPI
"""

# Keyword matching
resume_skills = extract_skills(resume_text)
job_skills = extract_skills(job_description)

keyword_result = calculate_match_score(
    resume_skills,
    job_skills
)

# Semantic matching
semantic_score = calculate_semantic_similarity(
    resume_text,
    job_description
)

# Overall score
overall_score = calculate_overall_score(
    keyword_result["score"],
    semantic_score
)

print("\n========== FINAL AI RESUME MATCH REPORT ==========")

print("\nKeyword Score:", keyword_result["score"], "%")
print("Semantic Score:", semantic_score, "%")
print("Overall Match Score:", overall_score, "%")

print("\nMatching Skills:")
for skill in keyword_result["matched_skills"]:
    print("-", skill)

print("\nMissing Skills:")
for skill in keyword_result["missing_skills"]:
    print("-", skill)
