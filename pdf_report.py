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
        0,
        8,
        "Masar Al-Tamayuz | Executive Institutional Report",
        ln=True,
        align="C",
    )
    self.set_font("Helvetica", "I", 10)
    self.set_text_color(220, 230, 242)
    self.cell(
        0,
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
        0,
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

  # Metadata
  pdf.set_font("Helvetica", "", 10)
  pdf.set_text_color(60, 60, 60)
  pdf.cell(
      0,
      6,
      f"Report Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
      ln=True,
  )
  pdf.cell(0, 6, "Access Level: Entire College (Dean View)", ln=True)
  pdf.ln(4)

  # 1. KPIs
  pdf.set_font("Helvetica", "B", 13)
  pdf.set_text_color(20, 54, 93)
  pdf.cell(0, 8, "1. Key Performance Indicators (KPIs)", ln=True)
  pdf.set_font("Helvetica", "", 11)
  pdf.set_text_color(30, 30, 30)
  pdf.cell(0, 7, "- Total Surveyed Students: 54 students", ln=True)
  pdf.cell(0, 7, "- Overall Awareness Index: 76.2%", ln=True)
  pdf.cell(0, 7, "- English & Course Terminology Gap: 53.7%", ln=True)
  pdf.cell(0, 7, "- Unclear Vision / Career Confusion: 22.2%", ln=True)
  pdf.ln(4)

  # 2. Decision Cards
  pdf.set_font("Helvetica", "B", 13)
  pdf.set_text_color(20, 54, 93)
  pdf.cell(0, 8, "2. Automated Decision Cards & Intervention Plan", ln=True)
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
          "Priority: MEDIUM-HIGH | Career Path Workshops",
          (
              "Diagnosis: 22.2% of students have an unclear vision regarding"
              " their future career path."
          ),
          (
              "Action: Organize hands-on workshops and industry talks clarifying"
              " real-world job roles."
          ),
      ),
  ]

  for title, diag, action in cards:
    pdf.set_x(pdf.l_margin)
    pdf.set_font("Helvetica", "B", 11)
    if "CRITICAL" in title:
      pdf.set_text_color(180, 40, 40)
    elif "HIGH |" in title:
      pdf.set_text_color(200, 100, 0)
    else:
      pdf.set_text_color(20, 80, 140)
    pdf.multi_cell(pdf.epw, 6, title)

    pdf.set_x(pdf.l_margin)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(40, 40, 40)
    pdf.multi_cell(pdf.epw, 6, f"  {diag}")

    pdf.set_x(pdf.l_margin)
    pdf.multi_cell(pdf.epw, 6, f"  {action}")
    pdf.ln(3)

  # 3. Official Briefing
  pdf.set_x(pdf.l_margin)
  pdf.ln(2)
  pdf.set_font("Helvetica", "B", 13)
  pdf.set_text_color(20, 54, 93)
  pdf.cell(0, 8, "3. Executive Action Summary", ln=True)
  pdf.set_x(pdf.l_margin)
  pdf.set_font("Helvetica", "", 10)
  pdf.set_text_color(40, 40, 40)
  pdf.multi_cell(
      pdf.epw,
      6,
      (
          "Heads of Departments are requested to initiate the Phase-1 remedial"
          " schedule within two weeks and report initial student participation"
          " rates to the Dean's Office."
      ),
  )

  return bytes(pdf.output())
