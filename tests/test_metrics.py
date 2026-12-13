import unittest
import tempfile
from pathlib import Path

from codelens.analyzer.metrics import MetricsAnalyzer


class TestMetricsAnalyzer(unittest.TestCase):

    def test_analyze_file(self):

        code = """
import math

def calculate(a, b):
    if a > b:
        return a + b
    else:
        return a - b
"""

        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".py", encoding="utf-8", delete=False
        ) as file:
            file.write(code)
            file_path = file.name

        try:
            analyzer = MetricsAnalyzer()
            result = analyzer.analyze_file(file_path)

            self.assertEqual(result["file_name"], Path(file_path).name)
            self.assertGreater(result["lines_of_code"], 0)
            self.assertGreater(result["cyclomatic_complexity"], 1)
            self.assertIn("math", result["imports"])

        finally:
            Path(file_path).unlink()


if __name__ == "__main__":
    unittest.main()
