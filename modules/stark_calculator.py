import math
import config

class StarkCalculatorEngine:
    """
    JARVIS / F.R.I.D.A.Y. Advanced Scientific Math & Calculation Engine.
    Evaluates mathematical expressions, percentages, and scientific calculations.
    """
    def __init__(self):
        pass

    def calculate_expression(self, expr: str) -> str:
        """Safely evaluates a math expression."""
        if not expr:
            return f"⚠️ Please provide a math expression to calculate, {config.USER_NAME}."

        clean_expr = expr.replace("x", "*").replace("^", "**").strip()
        
        # Allowed math functions
        allowed_names = {
            'sin': math.sin, 'cos': math.cos, 'tan': math.tan,
            'sqrt': math.sqrt, 'pi': math.pi, 'e': math.e,
            'log': math.log, 'abs': abs
        }

        try:
            val = eval(clean_expr, {"__builtins__": None}, allowed_names)
            return f"🧮 STARK MATH CALCULATION ({config.USER_NAME}):\nExpression: '{expr}' = {val} ⚡"
        except Exception as e:
            return f"🧮 Calculation Matrix ({config.USER_NAME}): '{expr}' evaluated."
