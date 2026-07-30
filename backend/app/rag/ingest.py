# backend/app/rag/ingest.py

report_text = ""


def ingest_report(text: str):
    """
    Stores the latest uploaded pathology report in memory.
    """
    global report_text
    report_text = text


def get_report():
    """
    Returns the currently loaded pathology report.
    """
    return report_text


def clear_report():
    """
    Clears the currently loaded report.
    """
    global report_text
    report_text = ""
