
from utils.parser import extract_text_from_pdf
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
"""

# Calculate semantic similarity
score = calculate_semantic_similarity(
    resume_text,
    job_description
)

print("\n========== AI SEMANTIC MATCHING ==========")
print("Semantic Similarity Score:", score, "%")
