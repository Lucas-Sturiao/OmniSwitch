import subprocess
import platform
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches

class PowerPointConverter:

    @staticmethod
    def to_pdf(src: str, dest: str):
        """Usa LibreOffice para conversão fiel."""
        if PowerPointConverter._libreoffice_available():
            out_dir = str(Path(dest).parent)
            cmd = ["soffice", "--headless", "--convert-to", "pdf",
                   "--outdir", out_dir, src]
            subprocess.run(cmd, check=True, capture_output=True)
        else:
            raise RuntimeError(
                "LibreOffice não encontrado. Instale em libreoffice.org "
                "para converter PowerPoint com fidelidade."
            )

    @staticmethod
    def to_images(src: str, dest_prefix: str):
        """
        Exporta cada slide como PNG (requer LibreOffice ou Pillow+pdf2image).
        """
        if PowerPointConverter._libreoffice_available():
            out_dir = str(Path(dest_prefix).parent)
            subprocess.run(
                ["soffice", "--headless", "--convert-to", "png",
                 "--outdir", out_dir, src],
                check=True, capture_output=True
            )
        else:
            raise RuntimeError("LibreOffice necessário para exportar slides como imagem.")

    @staticmethod
    def _libreoffice_available() -> bool:
        cmd = "soffice" if platform.system() != "Windows" else "soffice.exe"
        try:
            subprocess.run([cmd, "--version"], capture_output=True, timeout=5)
            return True
        except (FileNotFoundError, subprocess.TimeoutExpired):
            return False