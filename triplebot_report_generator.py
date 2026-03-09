from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def generate_engineering_report(result, intelligence, prebim):

    file_path = "triplebot_engineering_report.pdf"

    c = canvas.Canvas(file_path, pagesize=A4)

    y = 800

    c.setFont("Helvetica", 14)
    c.drawString(50, y, "TRIPLE BOT – Engineering Report")

    y -= 40

    c.setFont("Helvetica", 11)
    c.drawString(50, y, "Structural Validation Result")

    y -= 30
    c.drawString(50, y, f"Status: {result['status']}")

    y -= 20
    c.drawString(50, y, f"Column Utilization: {result['column_utilization']}")

    y -= 20
    c.drawString(50, y, f"Soil Utilization: {result['soil_utilization']}")

    y -= 40

    c.drawString(50, y, "Engineering Recommendation")

    y -= 20
    c.drawString(50, y, intelligence["recommendation"])

    y -= 40

    c.drawString(50, y, "Pre-BIM Validation")

    y -= 20
    c.drawString(50, y, f"Total Load: {prebim['total_load']} kN")

    y -= 20
    c.drawString(50, y, f"Foundation Area: {prebim['foundation_area']} m2")

    y -= 20
    c.drawString(50, y, f"Soil Pressure: {prebim['soil_pressure']} kN/m2")

    y -= 20
    c.drawString(50, y, f"Required Area: {prebim['required_area']} m2")

    y -= 20
    c.drawString(50, y, f"Utilization: {prebim['utilization']}")

    y -= 20
    c.drawString(50, y, f"Status: {prebim['status']}")

    c.save()

    return file_path
