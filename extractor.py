# extractor.py
import os

def extract_text_from_txt(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def extract_text_from_docx(path):
    from docx import Document
    doc = Document(path)
    paragraphs = [p.text for p in doc.paragraphs]
    return '\n'.join(paragraphs)

def extract_text_from_pdf(path):
    from io import StringIO
    from pdfminer.high_level import extract_text_to_fp
    output_string = StringIO()
    with open(path, 'rb') as f:
        extract_text_to_fp(f, output_string)
    return output_string.getvalue()

def extract_text(path):
    _, ext = os.path.splitext(path.lower())
    if ext in ['.txt']:
        return extract_text_from_txt(path)
    if ext in ['.docx']:
        return extract_text_from_docx(path)
    if ext in ['.pdf']:
        return extract_text_from_pdf(path)
    raise ValueError("Unsupported file type: " + ext)
