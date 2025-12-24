import pdfplumber
from io import BytesIO

def extract_text_from_pdf_bytes(pdf_bytes: bytes):
    pages = []

    with pdfplumber.open(BytesIO(pdf_bytes)) as pdf:
        for page_number, page in enumerate(pdf.pages, start=1):
            text = page.extract_text()
            if text:
                pages.append({
                    "page": page_number,
                    "text": text.strip()
                })

    return pages
