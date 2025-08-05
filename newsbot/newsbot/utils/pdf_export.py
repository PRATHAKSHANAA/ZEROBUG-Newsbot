from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def export_news_to_pdf(company_reports, file_path="news_report.pdf"):
    """
    Exports the given company news reports (list of markdown/text strings) to a PDF.
    """
    doc = SimpleDocTemplate(file_path, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    for report in company_reports:
        story.append(Paragraph(report.replace("\n", "<br/>"), styles["Normal"]))
        story.append(Spacer(1, 12))

    doc.build(story)
    return file_path
