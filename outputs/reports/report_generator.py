from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
import os


def generate_report(data, filename="prediction_report.pdf"):

    os.makedirs("outputs/reports", exist_ok=True)

    filepath = os.path.join("outputs/reports", filename)

    doc = SimpleDocTemplate(filepath, pagesize=letter)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "<b>CryptoSense-AI Prediction Report</b>",
            styles["Title"]
        )
    )

    elements.append(
        Paragraph("<br/><br/>", styles["Normal"])
    )

    table_data = [
        ["Feature", "Value"],
        ["Open Price", data["open"]],
        ["High Price", data["high"]],
        ["Low Price", data["low"]],
        ["Close Price", data["close"]],
        ["Volume", data["volume"]],
        ["Market Cap", data["marketcap"]],
        ["Predicted Volatility", data["prediction"]],
        ["Risk Level", data["risk"]],
    ]

    table = Table(table_data)

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("BACKGROUND", (0, 1), (-1, -1), colors.beige),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("BOTTOMPADDING", (0, 0), (-1, 0), 12),
        ])
    )

    elements.append(table)

    doc.build(elements)

    return filepath