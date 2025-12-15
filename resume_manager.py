from pypdf import PdfReader
from docx import Document
import re
import os
from typing import List


# -------------------------
# Constants
# -------------------------
CANDIDATE_NAME = "Yashodh Chawla"


# -------------------------
# File loaders
# -------------------------

def load_pdf(path: str) -> str:
    """
    Load text from a PDF file.
    """
    reader = PdfReader(path)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text


def load_docx(path: str) -> str:
    """
    Load text from a DOCX file.
    """
    doc = Document(path)
    return "\n".join(p.text for p in doc.paragraphs)


# -------------------------
# Text cleaning
# -------------------------

def clean_text(text: str) -> str:
    """
    Basic resume text cleaning.
    - Normalizes whitespace
    - Removes excessive line breaks
    """
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# -------------------------
# Resume ingestion
# -------------------------

def ingest_resumes(files: List[str]):
    """
    Ingest resume files and return a structured list.

    Scope:
    - Single static resume (Option 1)
    - Deterministic metadata
    """

    resumes = []

    for i, path in enumerate(files):
        if not os.path.exists(path):
            raise FileNotFoundError(f"Resume not found: {path}")

        if path.lower().endswith(".pdf"):
            raw_text = load_pdf(path)
        elif path.lower().endswith(".docx"):
            raw_text = load_docx(path)
        else:
            raise ValueError("Unsupported file type. Use PDF or DOCX.")

        cleaned_text = clean_text(raw_text)

        resumes.append({
            "candidate_id": f"cand_{i+1}",
            "candidate_name": CANDIDATE_NAME,
            "resume_text": cleaned_text
        })

    return resumes
