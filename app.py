import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

from codelens.parser.python_parser import PythonParser
from codelens.analyzer.metrics import MetricsAnalyzer
from codelens.analyzer.smell_detector import SmellDetector


class CodeLensApp:

    def __init__(self, root):

        self.root = root
        self.root.title("CodeLens Lite - Python Analyzer")
        self.root.geometry("800x600")

        self.parser = PythonParser()
        self.metrics = MetricsAnalyzer()
        self.detector = SmellDetector()

        title = tk.Label(root, text="CodeLens Lite", font=("Arial", 24, "bold"))
        title.pack(pady=15)

        subtitle = tk.Label(
            root, text="Smart Python Code Analysis Tool", font=("Arial", 12)
        )
        subtitle.pack()

        self.file_label = tk.Label(root, text="No file selected", font=("Arial", 10))
        self.file_label.pack(pady=10)

        select_button = tk.Button(
            root, text="Select Python File", command=self.select_file
        )
        select_button.pack(pady=5)

        analyze_button = tk.Button(root, text="Analyze Code", command=self.analyze_code)
        analyze_button.pack(pady=5)

        self.output = scrolledtext.ScrolledText(
            root, width=90, height=22, font=("Consolas", 10)
        )
        self.output.pack(padx=15, pady=15)

        self.file_path = None

    def select_file(self):

        self.file_path = filedialog.askopenfilename(
            filetypes=[("Python Files", "*.py")]
        )

        if self.file_path:
            self.file_label.config(text=self.file_path)

    def analyze_code(self):

        if not self.file_path:
            messagebox.showwarning("Warning", "Please select a Python file first.")
            return

        try:

            module = self.parser.parse_file(self.file_path)

            metrics = self.metrics.analyze_file(self.file_path)

            with open(self.file_path, "r", encoding="utf-8") as file:
                source_code = file.read()

            smells = self.detector.detect_smells(source_code)

            self.output.delete("1.0", tk.END)

            self.output.insert(tk.END, "===== CODELENS LITE RESULTS =====\n\n")

            self.output.insert(tk.END, f"File: {metrics['file_name']}\n")
            self.output.insert(tk.END, f"Classes: {len(module.classes)}\n")
            self.output.insert(tk.END, f"Functions: {len(module.functions)}\n")
            self.output.insert(tk.END, f"Lines of Code: {metrics['lines_of_code']}\n")

            self.output.insert(tk.END, "\n===== CODE METRICS =====\n")
            self.output.insert(
                tk.END, f"Complexity: {metrics['cyclomatic_complexity']}\n"
            )
            self.output.insert(tk.END, f"Coupling: {metrics['coupling']}\n")

            self.output.insert(tk.END, "\n===== CODE SMELLS =====\n")

            if smells:
                for smell in smells:
                    self.output.insert(
                        tk.END, f"{smell['type']} - Line {smell['line']}\n"
                    )
            else:
                self.output.insert(tk.END, "No code smells detected.\n")

            self.output.insert(tk.END, "\nAnalysis Completed!")

        except Exception as error:

            messagebox.showerror("Analysis Error", str(error))


if __name__ == "__main__":

    root = tk.Tk()
    app = CodeLensApp(root)
    root.mainloop()
