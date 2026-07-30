# backend/app/rag/query.py

import os

from dotenv import load_dotenv
from google import genai

from app.rag.ingest import get_report

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def ask_question(question: str):
    """
    Answers questions based ONLY on the uploaded pathology report.
    """

    report = get_report()

    if not report.strip():
        return {
            "answer": "No pathology report has been uploaded yet."
        }

    prompt = f"""
You are OncoAssist AI, an AI assistant for pathology reports.

STRICT RULES:
- Answer ONLY using the uploaded pathology report.
- Never make up or assume information.
- If the answer is not present in the report, say:
  "I could not find that information in the uploaded pathology report."
- Keep answers concise, professional and medically accurate.

Uploaded Pathology Report
=========================

{report}

=========================

User Question:
{question}

If the user asks for a summary, return it in this format:

Patient:
Diagnosis:
Cancer Type:
Stage:
Biomarkers:
Treatment Recommendations:
Prognosis (if mentioned):
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents=prompt,
        )

        return {
            "answer": response.text
        }

    except Exception as e:
        return {
            "answer": f"AI Error: {str(e)}"
        }
