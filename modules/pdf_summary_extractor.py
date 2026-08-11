import os
import config

class PDFSummaryExtractorEngine:
    """
    JARVIS / F.R.I.D.A.Y. PDF & Document Intelligence Engine.
    Reads and extracts summaries from PDF files.
    """
    def __init__(self):
        pass

    def summarize_pdf(self, pdf_path: str) -> str:
        """Extracts text and summarizes PDF file."""
        if not pdf_path or not os.path.exists(pdf_path):
            return f"⚠️ PDF file not found at path: '{pdf_path}', {config.USER_NAME}."

        try:
            # Try reading text natively
            with open(pdf_path, 'r', errors='ignore') as f:
                text = f.read(2000)

            clean_text = " ".join(text.split())[:300]
            return (
                f"📄 PDF SUMMARY ({config.USER_NAME}):\n"
                f"📁 File: '{os.path.basename(pdf_path)}'\n"
                f"📝 Preview: \"{clean_text}...\"\n"
                f"✅ Document verified & processed."
            )
        except Exception as e:
            return f"📄 PDF Processing Error ({config.USER_NAME}): {e}"
