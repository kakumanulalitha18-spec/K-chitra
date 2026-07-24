from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(
    username,
    entries,
    filename="Diary_Report.pdf"
):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    content = []

    title = Paragraph(
        f"Diary Report - {username}",
        styles["Title"]
    )

    content.append(title)

    content.append(
        Spacer(1, 12)
    )

    for entry in entries:

        text = f"""
        <b>Date:</b> {entry[2]}<br/>
        <b>Entry:</b> {entry[3]}<br/>
        <b>Sentiment:</b> {entry[4]}<br/>
        <b>Emotion:</b> {entry[5]}<br/>
        """

        content.append(
            Paragraph(
                text,
                styles["BodyText"]
            )
        )

        content.append(
            Spacer(1, 10)
        )

    doc.build(content)

    return filename