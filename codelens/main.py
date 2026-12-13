from pathlib import Path

from codelens.parser.python_parser import PythonParser
from codelens.analyzer.metrics import MetricsAnalyzer
from codelens.analyzer.smell_detector import SmellDetector


def main():

    project_path = input("Enter Python file path: ")

    path = Path(project_path)

    if not path.exists() or path.suffix != ".py":
        print("Invalid Python file path!")
        return

    parser = PythonParser()
    metrics = MetricsAnalyzer()
    detector = SmellDetector()

    print("\n===== CODELENS LITE ANALYSIS =====")

    module_info = parser.parse_file(path)

    print("\nClasses:", len(module_info.classes))
    print("Functions:", len(module_info.functions))
    print("Lines of Code:", module_info.lines_of_code)

    results = metrics.analyze_file(path)

    print("\n===== CODE METRICS =====")
    print("Cyclomatic Complexity:", results["cyclomatic_complexity"])
    print("Coupling:", results["coupling"])

    source_code = path.read_text(encoding="utf-8")

    smells = detector.detect_smells(source_code)

    print("\n===== CODE SMELLS =====")

    if smells:
        for smell in smells:
            print(smell["type"], "| Line:", smell["line"], "|", smell["message"])
    else:
        print("No code smells detected.")

    print("\nAnalysis Completed!")


if __name__ == "__main__":
    main()
