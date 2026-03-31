import tkinter as tk
from tkinter import ttk


class FileSelector(tk.Frame):
    """Campo de texto + botão para selecionar arquivo."""

    def __init__(self, parent, textvariable: tk.StringVar,
                 on_select_callback, **kwargs):
        super().__init__(parent, **kwargs)
        self._callback = on_select_callback

        self.entry = tk.Entry(
            self,
            textvariable=textvariable,
            font=("Segoe UI", 10),
            width=44,
            state="readonly"
        )
        self.entry.pack(side="left", padx=(0, 8))

        self.button = tk.Button(
            self,
            text="Selecionar arquivo",
            command=self._callback
        )
        self.button.pack(side="left")


class FormatSelector(tk.Frame):
    """Label + Combobox para escolher o formato de saída."""

    def __init__(self, parent, textvariable: tk.StringVar, **kwargs):
        super().__init__(parent, **kwargs)

        tk.Label(
            self,
            text="Converter para:",
            font=("Segoe UI", 10)
        ).pack(side="left")

        self.combobox = ttk.Combobox(
            self,
            textvariable=textvariable,
            state="readonly",
            width=12
        )
        self.combobox.pack(side="left", padx=10)

    def set_options(self, options: list[str]):
        """Atualiza as opções disponíveis e seleciona a primeira."""
        self.combobox["values"] = options
        if options:
            self.combobox.current(0)


class StatusBar(tk.Frame):
    """Barra inferior com texto de status e barra de progresso."""

    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)

        self._var = tk.StringVar(value="Selecione um arquivo para começar.")

        self.progress = ttk.Progressbar(
            self,
            mode="indeterminate",
            length=400
        )
        self.progress.pack(pady=(0, 6))

        self.label = tk.Label(
            self,
            textvariable=self._var,
            font=("Segoe UI", 9),
            fg="gray"
        )
        self.label.pack()

    def set_status(self, message: str):
        self._var.set(message)

    def start(self):
        self.progress.start()

    def stop(self):
        self.progress.stop()


class ConvertButton(tk.Button):
    """Botão principal de conversão com estilo próprio."""

    def __init__(self, parent, command, **kwargs):
        super().__init__(
            parent,
            text="Converter",
            font=("Segoe UI", 11, "bold"),
            bg="#4A90D9",
            fg="white",
            relief="flat",
            padx=20,
            pady=8,
            cursor="hand2",
            command=command,
            **kwargs
        )