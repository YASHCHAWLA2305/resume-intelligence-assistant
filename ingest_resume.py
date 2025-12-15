from pypdf import PdfReader
from docx import Document
import re

def load_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text += (page.extract_text() or "") + "\n"
    return text

def load_docx(path):
    doc = Document(path)
    return "\n".join(p.text for p in doc.paragraphs)

def clean_text(text):
    text = re.sub(r"\s+", " ", text)
    return text.strip()

if __name__ == "__main__":
    path = "C:/Users/Sham Sunder Chawla/Desktop/resume-intelligence-assistant/data/Yashodh Chawla.pdf"  # change if DOCX

    if path.endswith(".pdf"):
        raw_text = load_pdf(path)
    else:
        raw_text = load_docx(path)

    cleaned_text = clean_text(raw_text)

    print("✅ Resume loaded successfully")
    print("Characters:", len(cleaned_text))
    print("\nSample output:\n")
    print(cleaned_text)
