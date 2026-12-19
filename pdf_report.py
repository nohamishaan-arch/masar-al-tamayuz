from fpdf import FPDF


def generate_english_pdf(*args, **kwargs):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=14)
    pdf.cell(0, 12, text="Masar Al-Tamayuz Report", new_x="LMARGIN", new_y="NEXT", align="C")

    pdf.set_font("Helvetica", size=11)
    pdf.ln(5)
    pdf.multi_cell(0, 8, text="This is an auto-generated PDF report from the Masar Al-Tamayuz dashboard.")

    # إذا تم تمرير أي بيانات أو عناوين إضافية من app.py
    if args:
        pdf.ln(4)
        for item in args:
            pdf.multi_cell(0, 8, text=str(item)[:200].encode("latin-1", "replace").decode("latin-1"))

    return bytes(pdf.output())

