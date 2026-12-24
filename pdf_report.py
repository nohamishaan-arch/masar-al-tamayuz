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
        "Masar Al-Tamayuz | Executive Institutional Report",
        ln=True,
        align="C",
    )
    self.set_font("Helvetica", "I", 10)
    self.set_text_color(220, 230, 242)
    self.cell(
        190,
        6,
        (
            "AI-Powered First-Year Awareness & Academic Intervention Platform"
            " | Al-Tamayuz College"
        ),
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
        (
            "Confidential & Strictly Anonymized Data | Al-Tamayuz College |"
            f" Page {self.page_no()}"
        ),
        align="C",
    )


def generate_english_pdf(*args, **kwargs):
  pdf = MasarPDF()
  pdf.add_page()
  pdf.set_auto_page_break(auto=True, margin=18)

  pdf.set_font("Helvetica", "", 10)
  pdf.set_text_color(60, 60, 60)
  pdf.cell(
      180,
      6,
      f"Report Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
      ln=True,
  )
  pdf.cell(180, 6, "Access Level: Entire College (Dean View)", ln=True)
  pdf.ln(4)

  pdf.set_font("Helvetica", "B", 13)
  pdf.set_text_color(20, 54, 93)
  pdf.cell(180, 8, "1. Key Performance Indicators (KPIs)", ln=True)
  pdf.set_font("Helvetica", "", 11)
  pdf.set_text_color(30, 30, 30)
  pdf.cell(180, 7, "- Total Surveyed Students: 54 students", ln=True)
  pdf.cell(180, 7, "- Overall Awareness Index: 76.2%", ln=True)
  pdf.cell(180, 7, "- English & Course Terminology Gap: 53.7%", ln=True)
  pdf.cell(180, 7, "- Unclear Vision / Career Confusion: 22.2%", ln=True)
  pdf.ln(4)

  pdf.set_font("Helvetica", "B", 13)
  pdf.set_text_color(20, 54, 93)
  pdf.cell(180, 8, "2. Automated Decision Cards & Intervention Plan", ln=True)
  pdf.ln(2)

  cards = [
      (
          "Priority: CRITICAL | Remedial Lectures & Terminology Support",
          (
              "Diagnosis: 53.7% of students struggle with English terminology"
              " and core subjects."
          ),
          (
              "Action: Schedule weekly foundational remedial lectures focusing"
              " on English academic terms."
          ),
      ),
      (
          "Priority: HIGH | Peer Mentoring & Active Learning Groups",
          (
              "Diagnosis: 61.1% face difficulties transitioning from"
              " memorization to self-directed learning."
          ),
          (
              "Action: Establish peer mentoring groups pairing first-year"
              " students with senior high-achievers."
          ),
      ),
      (
          "Priority
