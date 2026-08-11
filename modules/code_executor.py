import sys
import io
import contextlib
import config

class DynamicCodeExecutor:
    """
    Dynamic Python Code Executor for J.A.R.V.I.S.
    Executes Python scripts on-the-fly and returns captured output and exceptions.
    Allows JARVIS to write and test code dynamically!
    """
    def __init__(self):
        pass

    def execute_python_script(self, code_string: str) -> str:
        """
        Executes Python code dynamically and captures stdout & stderr.
        """
        buffer = io.StringIO()

        # Define safe environment variables
        exec_globals = {
            "__name__": "__main__",
            "config": config
        }

        try:
            with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(buffer):
                exec(code_string, exec_globals)
            output = buffer.getvalue().strip()
            if not output:
                output = "Code executed successfully with zero stdout output."
            return f"Execution Result:\n{output}"
        except Exception as e:
            return f"Runtime Error during dynamic code execution:\n{type(e).__name__}: {e}"
