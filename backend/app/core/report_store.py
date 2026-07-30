report_text = ""


def set_report(text: str):
    global report_text
    report_text = text


def get_report():
    return report_text
