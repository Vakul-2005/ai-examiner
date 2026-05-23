from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def generate_report(name, subject, score, keywords, words):
    file_name = f"{name}_report.pdf"
    c = canvas.Canvas(file_name, pagesize=letter)

    c.setFont("Helvetica-Bold", 16)
    c.drawString(100, 750, "AI Exam Evaluation Report")

    c.setFont("Helvetica", 12)
    c.drawString(100, 700, f"Student Name: {name}")
    c.drawString(100, 680, f"Subject: {subject}")
    c.drawString(100, 660, f"Final Score: {score}/10")
    c.drawString(100, 640, f"Keyword Matches: {keywords}")
    c.drawString(100, 620, f"Word Count: {words}")

    if score >= 8:
        grade = "Excellent"
    elif score >= 5:
        grade = "Good"
    else:
        grade = "Needs Improvement"

    c.drawString(100, 600, f"Grade: {grade}")

    c.save()
    return file_name