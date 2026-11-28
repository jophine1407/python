
import os

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

# STEP 1: Get the folder where create_pdf.py is located
folder_path = os.path.dirname(os.path.abspath(__file__))

# STEP 2: Set PDF file location
pdf_path = os.path.join(folder_path, "my_document.pdf")

# STEP 3: Create PDF document
pdf = SimpleDocTemplate(
    pdf_path,
    pagesize=A4,
    rightMargin=60,
    leftMargin=60,
    topMargin=60,
    bottomMargin=60
)

# STEP 4: Create styles
styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "MyTitle",
    parent=styles["Title"],
    fontSize=24,
    textColor=colors.darkblue,
    alignment=TA_CENTER,
    spaceAfter=20
)

heading_style = ParagraphStyle(
    "MyHeading",
    parent=styles["Heading2"],
    fontSize=16,
    textColor=colors.darkblue,
    spaceBefore=15,
    spaceAfter=10
)

body_style = ParagraphStyle(
    "MyBody",
    parent=styles["BodyText"],
    fontSize=11,
    leading=18,
    textColor=colors.black,
    spaceAfter=10
)

# STEP 5: Add PDF content
content = []

content.append(
    Paragraph("Python Programming", title_style)
)

content.append(Spacer(1, 15))

content.append(
    Paragraph("Introduction", heading_style)
)

content.append(
    Paragraph(
        "Python is a popular programming language. "
        "It is easy to learn and understand. "
        "Python is widely used in Artificial Intelligence "
        "and Machine Learning.",
        body_style
    )
)

content.append(
    Paragraph("Python Basics", heading_style)
)

paragraphs = [
    "Python supports different data types.",
    "Variables are used to store information.",
    "Python supports lists, tuples and dictionaries.",
    "Functions help to reuse code.",
    "Python supports object oriented programming."
]

for text in paragraphs:
    content.append(Paragraph(text, body_style))

content.append(
    Paragraph("File Handling and JSON", heading_style)
)

content.append(
    Paragraph(
        "File handling is used to read and write files. "
        "JSON is used to store and exchange data.",
        body_style
    )
)

content.append(
    Paragraph("Applications of Python", heading_style)
)

applications = [
    "Python is widely used in Artificial Intelligence.",
    "Machine Learning uses Python libraries.",
    "Pandas is used for data analysis.",
    "NumPy is used for numerical calculations.",
    "Matplotlib is used for data visualization.",
    "Python is also used in web development."
]

for text in applications:
    content.append(Paragraph("• " + text, body_style))


# STEP 6: Add page number
def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 9)
    canvas.setFillColor(colors.grey)

    canvas.drawCentredString(
        A4[0] / 2,
        30,
        f"Page {doc.page}"
    )

    canvas.restoreState()


# STEP 7: Generate PDF
pdf.build(
    content,
    onFirstPage=add_page_number,
    onLaterPages=add_page_number
)


# STEP 8: Verify PDF is saved
if os.path.isfile(pdf_path):

    print("\nSUCCESS! PDF SAVED.")
    print("File location:", pdf_path)
    print("File size:", os.path.getsize(pdf_path), "bytes")

    # STEP 9: Open the saved PDF
    os.startfile(pdf_path)

else:
    print("\nERROR: PDF was not saved!")
