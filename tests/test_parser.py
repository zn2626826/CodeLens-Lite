import unittest
import tempfile
from pathlib import Path

from codelens.parser.python_parser import PythonParser


class TestPythonParser(unittest.TestCase):

    def test_parse_file(self):

        code = """
class Student:
    def display(self, name):
        print(name)

def greet():
    print("Hello")
"""

        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".py", encoding="utf-8", delete=False
        ) as file:
            file.write(code)
            file_path = file.name

        try:
            parser = PythonParser()
            result = parser.parse_file(file_path)

            self.assertEqual(len(result.classes), 1)
            self.assertEqual(result.classes[0].name, "Student")
            self.assertEqual(len(result.functions), 1)
            self.assertEqual(result.functions[0].name, "greet")

        finally:
            Path(file_path).unlink()


if __name__ == "__main__":
    unittest.main()
