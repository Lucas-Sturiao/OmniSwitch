import csv
import openpyxl
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors

class ExcelConverter:

    @staticmethod
    def to_csv(src: str, dest: str):
        wb = openpyxl.load_workbook(src, data_only=True)
        ws = wb.active
        with open(dest, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            for row in ws.iter_rows(values_only=True):
                writer.writerow([str(c) if c is not None else "" for c in row])

    @staticmethod
    def to_pdf(src: str, dest: str):
        wb = openpyxl.load_workbook(src, data_only=True)
        ws = wb.active
        data = []
        for row in ws.iter_rows(values_only=True):
            data.append([str(c) if c is not None else "" for c in row])

        doc = SimpleDocTemplate(dest, pagesize=landscape(A4))
        table = Table(data)
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#4A90D9")),
            ("TEXTCOLOR",  (0, 0), (-1, 0), colors.white),
            ("FONTSIZE",   (0, 0), (-1, -1), 8),
            ("GRID",       (0, 0), (-1, -1), 0.5, colors.grey),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1),
             [colors.white, colors.HexColor("#F5F5F5")]),
        ]))
        doc.build([table])