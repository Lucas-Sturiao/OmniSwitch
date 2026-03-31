import tkinter as tk
from tkinter import filedialog, messagebox
from ui.widgets import FileSelector, FormatSelector, StatusBar, ConvertButton
from converters.pdf_converter import PDFConverter
from converters.word_converter import WordConverter
from converters.excel_converter import ExcelConverter
from converters.powerpoint_converter import PowerPointConverter

CONVERSIONS = {
    ".docx": [".pdf", ".txt"],
    ".pdf":  [".docx", ".txt"],
    ".xlsx": [".csv", ".pdf"],
    ".xls":  [".csv", ".xlsx"],
    ".pptx": [".pdf", ".png"],
    ".txt":  [".pdf", ".docx"],
}

class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("File Converter")
        self.root.geometry("600x420")
        self.root.resizable(False, False)

        self.file_path = tk.StringVar()
        self.output_format = tk.StringVar()

        self._build_ui()

    def _build_ui(self):
        # Título
        tk.Label(
            self.root,
            text="Conversor de Arquivos",
            font=("Segoe UI", 16, "bold")
        ).pack(pady=(24, 4))

        tk.Label(
            self.root,
            text="Word · PDF · Excel · PowerPoint",
            font=("Segoe UI", 10),
            fg="gray"
        ).pack()

        # Seleção de arquivo (widget reutilizável)
        self.file_selector = FileSelector(
            self.root,
            textvariable=self.file_path,
            on_select_callback=self._select_file
        )
        self.file_selector.pack(fill="x", padx=20, pady=10)

        # Seleção de formato de saída (widget reutilizável)
        self.format_selector = FormatSelector(
            self.root,
            textvariable=self.output_format
        )
        self.format_selector.pack(fill="x", padx=20, pady=4)

        # Barra de status e progresso (widget reutilizável)
        self.status_bar = StatusBar(self.root)
        self.status_bar.pack(pady=10)

        # Botão converter (widget reutilizável)
        ConvertButton(
            self.root,
            command=self._convert
        ).pack(pady=16)

    def _select_file(self):
        path = filedialog.askopenfilename(
            filetypes=[
                ("Todos suportados", "*.docx *.pdf *.xlsx *.xls *.pptx *.txt"),
                ("Word",        "*.docx"),
                ("PDF",         "*.pdf"),
                ("Excel",       "*.xlsx *.xls"),
                ("PowerPoint",  "*.pptx"),
                ("Texto",       "*.txt"),
            ]
        )
        if not path:
            return

        self.file_path.set(path)

        ext = "." + path.rsplit(".", 1)[-1].lower()
        options = CONVERSIONS.get(ext, [])

        self.format_selector.set_options(options)
        self.status_bar.set_status(f"Arquivo: {path.split('/')[-1]}")

    def _convert(self):
        src = self.file_path.get()
        fmt = self.output_format.get()

        if not src or not fmt:
            messagebox.showwarning("Atenção", "Selecione um arquivo e um formato.")
            return

        out_path = filedialog.asksaveasfilename(
            defaultextension=fmt,
            filetypes=[(fmt.upper(), f"*{fmt}")]
        )
        if not out_path:
            return

        self.status_bar.start()
        self.status_bar.set_status("Convertendo...")
        self.root.update()

        try:
            self._run_conversion(src, fmt, out_path)
            self.status_bar.set_status(f"Salvo em: {out_path.split('/')[-1]}")
            messagebox.showinfo("Sucesso", f"Arquivo salvo em:\n{out_path}")
        except Exception as e:
            messagebox.showerror("Erro na conversão", str(e))
            self.status_bar.set_status("Erro na conversão.")
        finally:
            self.status_bar.stop()

    def _run_conversion(self, src: str, fmt: str, out_path: str):
        ext = "." + src.rsplit(".", 1)[-1].lower()

        conversions = {
            (".docx", ".pdf"): lambda: WordConverter.to_pdf(src, out_path),
            (".docx", ".txt"): lambda: WordConverter.to_txt(src, out_path),
            (".txt",  ".pdf"): lambda: WordConverter.to_pdf(src, out_path),
            (".txt",  ".docx"):lambda: WordConverter.to_docx(src, out_path),
            (".pdf",  ".docx"): lambda: PDFConverter.to_docx(src, out_path),
            (".pdf",  ".txt"):  lambda: PDFConverter.to_txt(src, out_path),
            (".xlsx", ".csv"):  lambda: ExcelConverter.to_csv(src, out_path),
            (".xlsx", ".pdf"):  lambda: ExcelConverter.to_pdf(src, out_path),
            (".xls",  ".csv"):  lambda: ExcelConverter.to_csv(src, out_path),
            (".xls",  ".xlsx"): lambda: ExcelConverter.to_xlsx(src, out_path),
            (".pptx", ".pdf"):  lambda: PowerPointConverter.to_pdf(src, out_path),
            (".pptx", ".png"):  lambda: PowerPointConverter.to_images(src, out_path),
        }

        action = conversions.get((ext, fmt))
        if action:
            action()
        else:
            raise ValueError(f"Conversão {ext} → {fmt} não suportada.")