
import pdfplumber
import re


def extract_text_from_pdf(pdf_file):
    """
    Extract text from an uploaded PDF resume.
    """

    extracted_text = ""

    try:
        with pdfplumber.open(pdf_file) as pdf:

            for page in pdf.pages:
                page_text = page.extract_text()

                if page_text:
                    extracted_text += page_text + "\n"

        return clean_text(extracted_text)

    except Exception as e:
        raise ValueError(f"Error reading PDF: {e}")


def clean_text(text):
    """
    Clean unnecessary spaces and special characters.
    """

    text = re.sub(r"\s+", " ", text)

    text = re.sub(r"[^\w\s@.+#/-]", "", text)

    return text.strip()
