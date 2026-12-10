import pdfplumber
from docx import Document
from io import BytesIO

def extract_pdf(file):
    text = ""

    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += (page.extract_text() or "") + "\n"

    return text.strip()


def extract_docx(file):
    document = Document(file)

    text = "\n".join(
        paragraph.text
        for paragraph in document.paragraphs
    )

    return text.strip()