HTML Template + Python + Gmail SMTP Bulk Admit Card Sender

Guide -

Excel se data read kar paoge
Auto admit card generate kar paoge
Student photo render kar paoge
PDF bana paoge
Gmail se bulk mail bhej paoge



Main Point - if you are not using the predefine template then render with HTML Code

HTML Template
File Name:
template.html
Paste This Code
<!DOCTYPE html>
<html>
<head>
    <style>
        body{
            font-family: Arial;
            border:2px solid black;
            padding:20px;
        }

        .title{
            text-align:center;
            font-size:28px;
            font-weight:bold;
            color:red;
        }

        .photo{
            width:120px;
            height:140px;
            border:1px solid black;
        }

        table{
            width:100%;
            margin-top:20px;
        }

        td{
            padding:8px;
            font-size:18px;
        }

    </style>
</head>

<body>

<div class="title">
MCA Screening Test 2026
</div>

<table>
<tr>
<td>
<b>Form No:</b> {{ form_no }} <br><br>
<b>Name:</b> {{ name }} <br><br>
<b>Father Name:</b> {{ father_name }} <br><br>
<b>DOB:</b> {{ dob }} <br><br>
<b>Mobile:</b> {{ mobile }} <br><br>
<b>Venue:</b> {{ venue }} <br><br>
<b>System No:</b> {{ system_no }}
</td>

<td align="right">
<img src="{{ photo }}" class="photo">
</td>
</tr>
</table>

</body>
</html>

Install Required Libraries - 
pip install pandas openpyxl reportlab pillow

Install wkhtmltopdf

Ye HTML → PDF convert karega.

Download:

wkhtmltopdf Download

Install karo.

Usually path hota hai:

C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe

If you use own template file then file structure is that -

step 1 - AdmitCardProject/
│
├── data.xlsx
├── generate.py
├── template.png
├── photos/
├── output/

step - 2 Excel Sheet - 
| FormNo | Name | FatherName | DOB | Mobile | Email | TestDate | Center | ReportingTime | TestTime | Venue | SystemNo | Photo |
| ------ | ---- | ---------- | --- | ------ | ----- | -------- | ------ | ------------- | -------- | ----- | -------- | ----- |


Step 3 - 

Photos Folder
photos/
Inside: 
rahul.jpg
aman.jpg

Step - 4 Output

Automatically:

output/

Inside:

Rahul.pdf
Aman.pdf

Exactly same design me.

Bulk Mail Add Karna 

Install Required Libraries
pip install pandas openpyxl reportlab pillow

Run
python generate.py

Gmail Setup
Enable 2-Step Verification

Google Security Settings

Generate App Password

Google App Passwords

Use generated password here:

APP_PASSWORD = "abcd efgh ijkl mnop"


Important
Adjust Coordinates

Agar text thoda upar niche aaye:

c.drawString(x, y, value)

x/y change karke exact alignment kar sakte ho.


350 mails ek saath bhejne ke liye simple personal Gmail risky ho sakta hai, kyuki Google temporary block ya spam detect kar deta hai.
Isliye proper setup use karo.

BEST PRACTICAL OPTIONS

OPTION 1 — Google Workspace (Recommended)

Agar college domain hai:

noreply@college.edu

toh Google Workspace best hai.

Benefits:

✅ Higher mail limit
✅ Spam kam
✅ Professional mail
✅ Bulk sending safer

Daily limit approx:

1500–2000 mails/day

SAFE STRATEGY FOR 350 MAILS
Batch Sending

Example:

50 mails
↓
5–10 min wait
↓
next 50

Batch System Example
if index % 50 == 0:
    print("WAITING 5 MIN")
    time.sleep(300)



    PROFESSIONAL SUBJECT
Admit Card | MCA Screening Test 2026

PROFESSIONAL BODY
Dear Candidate,

Please find attached your Admit Card for MCA Screening Test 2026.

Important Instructions:
• Carry original Aadhaar Card
• Reach before reporting time
• Bring printed admit card

Regards
Department of Computer Application


GOOGLE APP PASSWORD - Mail send SMTP
Aapke paas:

noreply@csjmu.ac.in

STEP 1

Login karo:

noreply@csjmu.ac.in

STEP 2

Open:

Google Security Settings

STEP 3

Enable:

2-Step Verification

ON karo.

STEP 4

Open:

Google App Passwords

STEP 5

Select:
| Option | Value            |
| ------ | ---------------- |
| App    | Mail             |
| Device | Windows Computer |

STEP 6

Google dega:

abcd efgh ijkl mnop
STEP 7

Yahi code me paste karna hai:

APP_PASSWORD = "abcd efgh ijkl mnop"


INSTALL REQUIRED LIBRARIES

Open terminal:

pip install pandas openpyxl reportlab pillow
RUN
python generate.py

OUTPUT

Automatically:

✅ Exact admit card generated
✅ Student photo inserted
✅ PDF generated
✅ Official mail sent
✅ 300 ~ 500 students supported
✅ Bulk automation complete
