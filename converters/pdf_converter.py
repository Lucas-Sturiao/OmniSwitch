from pypdf import PdfReader
from docx import Document

class PDFConverter:

    @staticmethod
    def to_txt(src: str, dest: str):
        reader = PdfReader(src)
        with open(dest, "w", encoding="utf-8") as f:
            for page in reader.pages:
                f.write(page.extract_text() or "")
                f.write("\n\n")

    @staticmethod
    def to_docx(src: str, dest: str):
        reader = PdfReader(src)
        doc = Document()
        for page in reader.pages:
            text = page.extract_text() or ""
            for line in text.split("\n"):
                doc.add_paragraph(line)
            doc.add_page_break()
        doc.save(dest)