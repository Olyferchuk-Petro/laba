from docx import Document


def run():
    doc = Document()
    doc.add_paragraph("Моя лабораторна")
    return doc.paragraphs[0].text
