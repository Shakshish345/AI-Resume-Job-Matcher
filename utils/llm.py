
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)


def generate_resume_feedback(resume_text, job_description):

    prompt = f"""
You are a professional and factual AI Resume Consultant.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

STRICT RULES:
1. Use only information explicitly present in the resume.
2. Never invent experience, projects, technologies or achievements.
3. Never invent numbers, percentages or performance metrics.
4. Never assume a technology was used without evidence.
5. Do not convert training or academic projects into employment.
6. Never invent years or months of experience.
7. If information is missing, say "Not mentioned in resume".
8. Separate existing achievements from suggestions.
9. Use [actual metric] placeholders when measurements are unavailable.
10. Never claim production experience without evidence.

PROVIDE:

1. Resume and Job Description Match Analysis
2. Improved Professional Summary
3. Three Improved Resume Bullet Suggestions
4. Missing Skills
5. Practical Learning Roadmap

If you cannot verify a claim from the resume,
do not present it as a fact.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_tokens=2500
    )

    return response.choices[0].message.content
