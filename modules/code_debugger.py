import ast
import os
import config

class CodeDebuggerEngine:
    """
    JARVIS Automated Code Debugger & Syntax Analyzer AI.
    Inspects Python scripts or code snippets, identifies syntax errors, and suggests fixes.
    """
    def __init__(self):
        pass

    def debug_file(self, file_path: str) -> str:
        """Parses target Python file using AST parser to catch syntax errors."""
        clean_path = file_path.strip()
        if not os.path.exists(clean_path):
            return f"File '{clean_path}' not found, {config.USER_NAME}."

        try:
            with open(clean_path, "r", encoding="utf-8") as f:
                code_content = f.read()

            ast.parse(code_content)
            return f"CODE AUDIT PASSED 💡: '{clean_path}' has ZERO syntax errors! Clean compile!"
        except SyntaxError as se:
            return (
                f"SYNTAX ERROR DETECTED ⚠️ in '{clean_path}':\n"
                f"  - Line {se.lineno}: {se.msg}\n"
                f"  - Problem Snippet: {se.text.strip() if se.text else ''}"
            )
        except Exception as e:
            return f"File analysis error: {e}"

    def debug_snippet(self, code_snippet: str) -> str:
        """Parses inline code snippet for syntax errors."""
        try:
            ast.parse(code_snippet)
            return f"SNIPPET AUDIT PASSED 💡: Valid syntax!"
        except SyntaxError as se:
            return f"SYNTAX ERROR ⚠️ at line {se.lineno}: {se.msg}"
        except Exception as e:
            return f"Snippet error: {e}"
