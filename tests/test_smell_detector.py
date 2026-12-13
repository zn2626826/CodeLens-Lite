import unittest

from codelens.analyzer.smell_detector import SmellDetector


class TestSmellDetector(unittest.TestCase):

    def test_long_parameter_list(self):

        code = """
def calculate(a, b, c, d, e, f):
    return a + b + c + d + e + f
"""

        detector = SmellDetector()
        result = detector.detect_smells(code)

        smell_types = [smell["type"] for smell in result]

        self.assertIn("Long Parameter List", smell_types)

    def test_long_method(self):

        code = """
def long_function():
    a = 1
    b = 2
    c = 3
    d = 4
    e = 5
    f = 6
    g = 7
    h = 8
    i = 9
    j = 10
    k = 11
    l = 12
    m = 13
    n = 14
    o = 15
    p = 16
    q = 17
    r = 18
    s = 19
    t = 20
    u = 21
"""

        detector = SmellDetector()
        result = detector.detect_smells(code)

        smell_types = [smell["type"] for smell in result]

        self.assertIn("Long Method", smell_types)


if __name__ == "__main__":
    unittest.main()
