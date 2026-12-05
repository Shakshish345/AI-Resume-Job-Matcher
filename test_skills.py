
from utils.parser import extract_text_from_pdf
from utils.skills import extract_skills

pdf_path = "Shakshi Singh – Resume.pdf"

# Extract resume text
resume_text = extract_text_from_pdf(pdf_path)

# Extract skills
skills = extract_skills(resume_text)

print("\n========== SKILLS FOUND IN RESUME ==========\n")

for skill in skills:
    print("-", skill)

print("\nTotal skills found:", len(skills))
