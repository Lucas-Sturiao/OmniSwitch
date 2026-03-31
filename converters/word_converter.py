import subprocess
import platform
from pathlib import Path
from docx import Document
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm

class WordConverter:

    @staticmethod
    def to_pdf(src: str, dest: str):
        """
        Tenta usar LibreOffice para máxima fidelidade.
        Fallback para reportlab (só texto).
        """
        if WordConverter._libreoffice_available():
            WordConverter._libreoffice_convert(src, dest)
        else:
            WordConverter._reportlab_fallback(src, dest)

    @staticmethod
    def _libreoffice_available() -> bool:
        cmd = "soffice" if platform.system() != "Windows" else "soffice.exe"
        try:
            subprocess.run([cmd, "--version"],
                           capture_output=True, timeout=5)
            return True
        except (FileNotFoundError, subprocess.TimeoutExpired):
            return False

    @staticmethod
    def _libreoffice_convert(src: str, dest: str):
        out_dir = str(Path(dest).parent)
        cmd = ["soffice", "--headless", "--convert-to", "pdf",
               "--outdir", out_dir, src]
        subprocess.run(cmd, check=True, capture_output=True)

    @staticmethod
    def _reportlab_fallback(src: str, dest: str):
        doc = Document(src)
        c = canvas.Canvas(dest, pagesize=A4)
        w, h = A4
        y = h - 2 * cm
        for para in doc.paragraphs:
            if para.text.strip():
                c.setFont("Helvetica", 11)
                c.drawString(2 * cm, y, para.text[:100])
                y -= 0.7 * cm
                if y < 2 * cm:
                    c.showPage()
                    y = h - 2 * cm
        c.save()