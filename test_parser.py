
from utils.parser import extract_text_from_pdf

pdf_path = "Shakshi Singh – Resume.pdf"
text = extract_text_from_pdf(pdf_path)

print("\n========== EXTRACTED RESUME TEXT ==========\n")
print(text)
