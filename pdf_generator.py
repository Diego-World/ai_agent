from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def generate_pdf(content: str) -> BytesIO:
    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=50,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        name="TitleStyle",
        fontSize=18,
        spaceAfter=20
    )

    section_style = ParagraphStyle(
        name="SectionStyle",
        fontSize=14,
        spaceAfter=12
    )

    body_style = ParagraphStyle(
        name="BodyStyle",
        fontSize=11,
        spaceAfter=8
    )

    story = []

    story.append(Paragraph("AI Agent – Text Analysis Report", title_style))
    story.append(Spacer(1, 12))

    # separa PT / EN se possível
    if "Portuguese" in content and "English" in content:
        pt, en = content.split("English", 1)

        story.append(Paragraph("Português", section_style))
        for line in pt.split("\n"):
            if line.strip():
                story.append(Paragraph(line, body_style))

        story.append(PageBreak())

        story.append(Paragraph("English", section_style))
        for line in en.split("\n"):
            if line.strip():
                story.append(Paragraph(line, body_style))
    else:
        for line in content.split("\n"):
            if line.strip():
                story.append(Paragraph(line, body_style))

    doc.build(story)
    buffer.seek(0)

    return buffer
