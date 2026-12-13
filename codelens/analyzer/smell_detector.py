import ast


class SmellDetector:

    def detect_smells(self, source_code):

        tree = ast.parse(source_code)
        smells = []

        for node in ast.walk(tree):

            if isinstance(node, ast.FunctionDef):

                if len(node.body) > 20:
                    smells.append(
                        {
                            "type": "Long Method",
                            "name": node.name,
                            "line": node.lineno,
                            "message": "Function contains too many statements.",
                        }
                    )

                if len(node.args.args) > 5:
                    smells.append(
                        {
                            "type": "Long Parameter List",
                            "name": node.name,
                            "line": node.lineno,
                            "message": "Function has too many parameters.",
                        }
                    )

            if isinstance(node, ast.ClassDef):

                methods = [
                    item for item in node.body if isinstance(item, ast.FunctionDef)
                ]

                if len(methods) > 10:
                    smells.append(
                        {
                            "type": "Large Class",
                            "name": node.name,
                            "line": node.lineno,
                            "message": "Class contains too many methods.",
                        }
                    )

            if isinstance(node, ast.If):

                if isinstance(node.test, ast.Constant):
                    if node.test.value in (True, False):
                        smells.append(
                            {
                                "type": "Boolean Condition",
                                "name": "if statement",
                                "line": node.lineno,
                                "message": "Condition always evaluates to the same value.",
                            }
                        )

        # Duplicate Code Detection

        statements = {}

        for node in ast.walk(tree):

            if isinstance(node, ast.FunctionDef):

                code = ast.dump(node, include_attributes=False)

                if code in statements:
                    smells.append(
                        {
                            "type": "Duplicate Code",
                            "name": node.name,
                            "line": node.lineno,
                            "message": "Similar function code already exists.",
                        }
                    )

                else:
                    statements[code] = node.name

        return smells
