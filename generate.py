import pandas as pd
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import smtplib
import time

from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.text import MIMEText
from email import encoders


# =========================================================
# OFFICIAL GMAIL DETAILS
# =========================================================

EMAIL = "noreply@csjmu.ac.in"

# GOOGLE APP PASSWORD HERE
APP_PASSWORD = "PASTE_APP_PASSWORD_HERE"


# =========================================================
# READ EXCEL FILE
# =========================================================

df = pd.read_excel("data.xlsx")


# =========================================================
# PDF PAGE SIZE
# =========================================================

width, height = A4


# =========================================================
# SMTP LOGIN ONLY ONCE
# =========================================================

server = smtplib.SMTP("smtp.gmail.com", 587)

server.starttls()

server.login(EMAIL, APP_PASSWORD)

print("SMTP LOGIN SUCCESS")


# =========================================================
# LOOP THROUGH ALL STUDENTS
# =========================================================

for index, row in df.iterrows():

    # =====================================================
    # PDF NAME
    # =====================================================

    pdf_name = f"output/{row['Name']}.pdf"

    c = canvas.Canvas(pdf_name, pagesize=A4)


    # =====================================================
    # BACKGROUND TEMPLATE
    # =====================================================

    c.drawImage(
        "template.png",
        0,
        0,
        width=width,
        height=height
    )


    # =====================================================
    # HIDE OLD PHOTO AREA
    # =====================================================

    c.setFillColorRGB(1, 1, 1)

    c.rect(745, 810, 180, 220, fill=1)


    # =====================================================
    # NEW PHOTO
    # =====================================================

    photo_path = f"photos/{row['Photo']}"

    c.drawImage(
        photo_path,
        760,
        820,
        width=150,
        height=170
    )


    # =====================================================
    # HIDE OLD TEXT
    # =====================================================

    c.setFillColorRGB(1, 1, 1)

    c.rect(250, 500, 500, 260, fill=1)


    # =====================================================
    # NEW TEXT
    # =====================================================

    c.setFillColorRGB(0, 0, 0)

    c.setFont("Helvetica-Bold", 15)

    c.drawString(270, 720, str(row['FormNo']))
    c.drawString(270, 690, str(row['Name']))
    c.drawString(270, 660, str(row['FatherName']))
    c.drawString(270, 630, str(row['DOB']))
    c.drawString(270, 600, str(row['Mobile']))
    c.drawString(270, 570, str(row['Email']))

    c.setFillColorRGB(0, 0, 1)

    c.drawString(270, 500, str(row['TestDate']))

    c.setFillColorRGB(1, 0, 0)

    c.drawString(270, 470, str(row['Center']))

    c.drawString(270, 430, str(row['ReportingTime']))
    c.drawString(270, 400, str(row['TestTime']))

    c.setFillColorRGB(0, 0, 0)

    c.drawString(270, 370, str(row['Venue']))

    c.setFillColorRGB(1, 0, 0)

    c.drawString(270, 340, str(row['SystemNo']))


    # =====================================================
    # SAVE PDF
    # =====================================================

    c.save()

    print(f"PDF GENERATED: {pdf_name}")


    # =====================================================
    # CREATE MAIL
    # =====================================================

    msg = MIMEMultipart()

    msg["From"] = EMAIL

    msg["To"] = row["Email"]

    msg["Subject"] = "Admit Card | MCA Screening Test 2026"


    # =====================================================
    # MAIL BODY
    # =====================================================

    body = f"""
Dear {row['Name']},

Please find attached your Admit Card for MCA Screening Test 2026.

Important Instructions:
- Carry printed admit card
- Carry original Aadhaar Card
- Reach before reporting time

Regards
Department of Computer Application
CSJMU
"""

    msg.attach(MIMEText(body, "plain"))


    # =====================================================
    # ATTACH PDF
    # =====================================================

    with open(pdf_name, "rb") as attachment:

        part = MIMEBase("application", "octet-stream")

        part.set_payload(attachment.read())

        encoders.encode_base64(part)

        part.add_header(
            "Content-Disposition",
            f"attachment; filename={row['Name']}.pdf"
        )

        msg.attach(part)


    # =====================================================
    # SEND MAIL
    # =====================================================

    try:

        server.send_message(msg)

        print(f"MAIL SENT TO: {row['Email']}")

    except Exception as e:

        print(f"FAILED: {row['Email']}")

        print(e)


    # =====================================================
    # DELAY
    # =====================================================

    time.sleep(8)


    # =====================================================
    # WAIT AFTER EVERY 50 MAILS
    # =====================================================

    if index != 0 and index % 50 == 0:

        print("WAITING 5 MINUTES...")

        time.sleep(300)


# =========================================================
# CLOSE SMTP
# =========================================================

server.quit()

print("ALL MAILS SENT SUCCESSFULLY")