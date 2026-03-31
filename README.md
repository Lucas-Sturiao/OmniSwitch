# File Converter

Conversor de arquivos com interface gráfica (Tkinter).

## Formatos suportados
- Word (.docx) → PDF, TXT
- PDF → Word (.docx), TXT
- Excel (.xlsx, .xls) → CSV, PDF
- PowerPoint (.pptx) → PDF, PNG

## Requisitos
- Python 3.10+
- [LibreOffice](https://www.libreoffice.org/) (recomendado para máxima fidelidade)

## Instalação
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```