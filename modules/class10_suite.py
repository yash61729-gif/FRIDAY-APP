import random
import config

class Class10AcademicSuite:
    """
    Class 10 Board Exam & Academic Master Suite Built Specifically for Adarsh!
    1. Class 10 Math Formula Sheet
    2. Class 10 Science Quick Revision
    3. Board Exam Time Management & Strategy Tips
    4. Important PYQs (Previous Years Questions)
    """
    def __init__(self):
        pass

    def class10_math_formulas(self) -> str:
        """Class 10 Mathematics Key Formulas."""
        return (
            f"📐 **CLASS 10 MATHEMATICS BOARD REVISION CHEAT SHEET** 🔢\n\n"
            f"  ✦ **Quadratic Equations**: `x = (-b ± √(b² - 4ac)) / 2a`\n"
            f"  ✦ **Discriminant D**: `D = b² - 4ac` (D > 0: 2 Real & Distinct roots, D = 0: Real & Equal roots)\n"
            f"  ✦ **Arithmetic Progression (AP)**: `aₙ = a + (n - 1)d`, `Sₙ = n/2 [2a + (n - 1)d]`\n"
            f"  ✦ **Trigonometry Identities**: \n"
            f"     • `sin²θ + cos²θ = 1`\n"
            f"     • `1 + tan²θ = sec²θ`\n"
            f"     • `1 + cot²θ = cosec²θ`\n"
            f"  ✦ **Coordinate Geometry**: Distance = `√((x₂ - x₁)² + (y₂ - y₁)²)`\n"
            f"  ✦ **Surface Area & Volumes**: Cylinder Volume = `πr²h`, Sphere Volume = `4/3 πr³`\n\n"
            f"  ✦ Keep practicing, {config.USER_NAME}! You are going to score 95%+ in Boards!"
        )

    def class10_science_revision(self) -> str:
        """Class 10 Science Key Concepts."""
        return (
            f"🔬 **CLASS 10 SCIENCE QUICK BOARD REVISION** ⚡\n\n"
            f"  ✦ **Electricity**: Ohm's Law `V = I × R`, Power `P = V × I = I²R`\n"
            f"  ✦ **Light Reflection & Refraction**: \n"
            f"     • Mirror Formula: `1/f = 1/v + 1/u`\n"
            f"     • Lens Formula: `1/f = 1/v - 1/u`\n"
            f"     • Power of Lens: `P = 1/f(in meters)` (Dioptres)\n"
            f"  ✦ **Carbon & its Compounds**: Covalent bonding, Tetravalency, Homologous Series, Functional Groups\n"
            f"  ✦ **Life Processes**: Aerobic vs Anaerobic Respiration, Nephron structure, Double Circulation in Heart\n"
            f"  ✦ **Magnetic Effects**: Right-Hand Thumb Rule, Fleming's Left-Hand Rule (Motors)"
        )

    def board_exam_tips(self) -> str:
        """Top Class 10 Board Exam Strategies."""
        return (
            f"🏆 **TOP 5 CLASS 10 BOARD EXAM STRATEGIES FOR {config.USER_NAME}** 📖\n\n"
            f"  1️⃣ **First 15 Minutes Reading Time**: Mark easy questions first and plan long answers.\n"
            f"  2️⃣ **Clean Presentation**: Underline key terms in Science & write step-by-step statements in Math.\n"
            f"  3️⃣ **NCERT Mastery**: 85%+ of Board questions come directly from NCERT examples & back exercises!\n"
            f"  4️⃣ **PYQs & Sample Papers**: Solve last 5 years PYQs in timed 3-hour exam conditions.\n"
            f"  5️⃣ **Diagrams**: Draw neat labeled diagrams in Biology & Physics with sharp pencil."
        )

    def class10_pyqs(self) -> str:
        """Important Class 10 Board Previous Years Questions."""
        return (
            f"🎯 **CLASS 10 BOARD HIGH-FREQUENCY QUESTIONS (PYQs)** ❓\n\n"
            f"  📌 **Math (3 Marks)**: Prove that √5 is an irrational number.\n"
            f"  📌 **Science (5 Marks)**: Draw schematic diagram of Human Heart and explain double circulation.\n"
            f"  📌 **Physics (3 Marks)**: Derive the relation for equivalent resistance in series & parallel combination.\n"
            f"  📌 **Chemistry (3 Marks)**: Explain why carbon forms covalent compounds rather than ionic compounds."
        )
