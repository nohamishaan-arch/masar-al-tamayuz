from datetime import datetime
from fpdf import FPDF


class MasarPDF(FPDF):
    def header(self):
        self.set_fill_color(20, 54, 93)
        self.rect(0, 0, 210, 28, "F")
        self.set_y(7)
        self.set_font("Helvetica", "B", 16)
        self.set_text_color(255, 255, 255)
        self.cell(
            190,
            8,
            "Masar Al-Tamayuz | Executive Report",
            ln=True,
            align="C",
        )
        self.set_font("Helvetica", "I", 10)
        self.set_text_color(220, 230, 242)
        self.cell(
            190,
            6,
            "Al-Tamayuz College | AI Awareness Platform",
            ln=True,
            align="C",
        )
        self.ln(12)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(128, 128, 128)
        self.cell(
            190,
            10,
            f"Confidential Data | Page {self.page_no()}",
            align="C",
        )


def generate_english_pdf(*args, **kwargs):
    pdf = MasarPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=18)

    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(60, 60, 60)
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    pdf.cell(180, 6, f"Report Date: {date_str}", ln=True)
    pdf.cell(180, 6, "Access Level: Dean View", ln=True)
    pdf.ln(4)

    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(20, 54, 93)
    pdf.cell(180, 8, "1. Key Performance Indicators", ln=True)
    pdf.set_font("Helvetica", "", 11)
    pdf.set_text_color(30, 30, 30)
    pdf.cell(180, 7, "- Total Students: 54", ln=True)
    pdf.cell(180, 7, "- Awareness Index: 76.2%", ln=True)
    pdf.cell(180, 7, "- English Terminology Gap: 53.7%", ln=True)
    pdf.cell(180, 7, "- Career Confusion: 22.2%", ln=True)
    pdf.ln(4)

    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(20, 54, 93)
    pdf.cell(180, 8, "2. Decision Cards & Action Plan", ln=True)
    pdf.ln(2)

    c1_t = "Priority: CRITICAL | Remedial Lectures"
    c1_d = "Diagnosis: 53.7% struggle with English terms."
    c1_a = "Action: Weekly foundational lectures."

    c2_t = "Priority: HIGH | Peer Mentoring"
    c2_d = "Diagnosis: 61.1% need self-learning support."
    c2_a = "Action: Pair first-year with senior students."

    c3_t = "Priority: MEDIUM-HIGH | Career Workshops"
    c3_d = "Diagnosis: 22.2% have unclear career vision."
    c3_a = "Action: Hands-on workshops and talks."

    cards = [
        (c1_t, c1_d, c1_a),
        (c2_t, c2_d, c2_a),
        (c3_t, c3_d, c3_a),
    ]

    for title, diag, action in cards:
        pdf.set_font("Helvetica", "B", 11)
        if "CRITICAL" in title:
            pdf.set_text_color(180, 40, 40)
        elif "HIGH |" in title:
            pdf.set_text_color(200, 100, 0)
        else:
            pdf.set_text_color(20, 80, 140)
        pdf.set_x(10)
        pdf.multi_cell(180, 6, title)
        pdf.set_font("Helvetica", "", 10)
        pdf.set_text_color(40, 40, 40)
        pdf.set_x(10)
        pdf.multi_cell(180, 6, f"  {diag}")
        pdf.set_x(10)
        pdf.multi_cell(180, 6, f"  {action}")
        pdf.ln(3)

    pdf.ln(2)
    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(20, 54, 93)
    pdf.cell(180, 8, "3. Executive Summary", ln=True)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(40, 40, 40)
    summary = (
        "Heads of Departments should start Phase-1 "
        "remedial lectures within two weeks and report "
        "student participation to the Dean's Office."
    )
    pdf.set_x(10)
    pdf.multi_cell(180, 6, summary)

    return bytes(pdf.output())
