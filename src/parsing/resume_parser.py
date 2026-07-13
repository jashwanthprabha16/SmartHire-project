import fitz  # PyMuPDF
import docx
import os


def extract_text_from_pdf(pdf_path):
    """
    Extract text from a PDF file.
    """
    text = ""

    document = fitz.open(pdf_path)

    for page in document:
        text += page.get_text()

    document.close()

    return text


def extract_text_from_docx(docx_path):
    """
    Extract text from a DOCX file.
    """
    document = docx.Document(docx_path)

    text = ""

    for para in document.paragraphs:
        text += para.text + "\n"

    return text


def extract_text(file_path):
    """
    Automatically detect file type and extract text.
    Supports PDF, DOCX and TXT files.
    """

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        return extract_text_from_pdf(file_path)

    elif extension == ".docx":
        return extract_text_from_docx(file_path)

    elif extension == ".txt":
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    else:
        raise ValueError("Unsupported file format.")