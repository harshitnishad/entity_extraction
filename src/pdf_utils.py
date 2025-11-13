import pdfplumber
from typing import List

def extract_text_from_pdf(pdf_path: str) -> List[str]:
    """
    Extract text from each page of a PDF and return as a list of strings.
    """
    pages = []
    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages, start=1):
            text = page.extract_text()
            if text:
                pages.append(text)
            else:
                print(f"[Warning] No text found on page {i}")
    return pages
