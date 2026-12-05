
from utils.parser import extract_text_from_pdf
from utils.llm import generate_resume_feedback

pdf_path = "Shakshi Singh – Resume.pdf"

resume_text = extract_text_from_pdf(pdf_path)

job_description = """
We are hiring a Junior AI Engineer.

Required skills:
Python, SQL, Machine Learning, Deep Learning,
NLP, Generative AI, LangChain, TensorFlow,
PyTorch, Docker, AWS and FastAPI.

Responsibilities:
Build AI applications, develop LLM solutions,
work with RAG pipelines and deploy AI models.
"""

print("\n========== AI RESUME FEEDBACK ==========\n")

feedback = generate_resume_feedback(
    resume_text,
    job_description
)

print(feedback)
