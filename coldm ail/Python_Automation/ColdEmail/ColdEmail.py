import argparse
import smtplib
from email.message import EmailMessage
import time
import csv
import os
import random
from dotenv import load_dotenv

load_dotenv()

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD")

SUBJECT = "Referral Request | 2026 Batch SDE Internship"

BODY_TEMPLATE = """
<html>
<body style="color:black; font-family:Arial, sans-serif; font-size:14px; line-height:1.6;">

<p>Dear {name},</p>

<p>I hope you are doing well.</p>

<p>My name is <b>Kriti Saraf</b>, and I am a final-year B.Tech student at <b>LNMIIT Jaipur</b>. I am writing to express my interest in <b>Software Engineering opportunities (including SDE Intern roles)</b> at your company.</p>

<p>I recently completed my <b>Software Engineering Internship at OneBanc Technologies Pvt. Ltd.</b>, where I contributed to backend modules for <b>production fintech systems</b>. My work involved API development, implementing business logic, debugging production issues, and collaborating through structured deployment and code review workflows.</p>

<p>In addition to my internship experience, I have built several projects including:</p>

<ul>
<li><b>Automatic Number Plate Recognition (ANPR) Platform</b> – A real-time detection system using YOLOv8, EasyOCR, Flask, FFmpeg, and React for live video stream processing.</li>

<li><b>JobHunt Portal</b> – A full-stack job platform with role-based authentication using JWT and REST APIs for job postings and applications.</li>

<li><b>Excelidraw</b> – A real-time collaborative whiteboard built using React, Next.js, WebSockets, Redis Pub/Sub, and PostgreSQL supporting concurrent users with synchronized canvas updates.</li>
</ul>

<p>Previously, I interned as a <b>Web Developer at FATAKPAY</b>, where I improved web interfaces, integrated APIs, and optimized application performance. I also completed a research internship at <b>DRDO (RCI Hyderabad)</b> focusing on image processing and computer vision pipelines.</p>

<p>I have strong proficiency in <b>C++, Python, Data Structures & Algorithms, and full-stack technologies including MongoDB, Express.js, React.js, and Node.js</b>. I am passionate about building scalable and reliable software systems.</p>

<p>
<b>Resume:</b><br>
<a href="https://drive.google.com/file/d/1rNk_RNO0aSmC1-1JW7OaSbk7My-OIpzA/view?usp=drive_link">View Resume</a>
</p>

<p>Thank you for your time and consideration. I would greatly appreciate the opportunity to connect.</p>

<p>
Warm regards,<br>
<b>Kriti Saraf</b><br>
Phone: +91 9749023400<br>
Email: sarafkriti4@gmail.com<br>
<a href="https://www.linkedin.com/in/kriti-saraf/">LinkedIn</a> |
<a href="https://github.com/Krits12345">GitHub</a>
</p>

</body>
</html>
"""

def send_email(name, receiver_email, dry_run=False):

    if not receiver_email or "@" not in receiver_email:
        print(f"Invalid email skipped: {receiver_email}")
        return

    personalized_body = BODY_TEMPLATE.format(name=name)

    msg = EmailMessage()
    msg["From"] = SENDER_EMAIL
    msg["To"] = receiver_email
    msg["Subject"] = SUBJECT
    msg.add_alternative(personalized_body, subtype="html")

    if dry_run:
        print(f"[DRY RUN] Would send email to {name} at {receiver_email}")
        return

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.send_message(msg)
            print(f"Email sent to {name} at {receiver_email}")
    except Exception as e:
        print(f"Failed to send email to {receiver_email}: {e}")

def main():
    parser = argparse.ArgumentParser(description="Send personalized referral emails from CSV")
    parser.add_argument("--csv", default="mail.csv")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    if not args.dry_run and (not SENDER_EMAIL or not SENDER_PASSWORD):
        print("Error: Set SENDER_EMAIL and SENDER_PASSWORD in .env file")
        return

    try:
        with open(args.csv, newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            next(reader)

            for row in reader:
                if len(row) >= 2:
                    name = row[0].strip()
                    email = row[1].strip()

                    send_email(name, email, dry_run=args.dry_run)

                    delay = random.uniform(12, 28)
                    print(f"Waiting {delay:.2f} seconds...")
                    time.sleep(delay)

    except FileNotFoundError:
        print(f"CSV file not found: {args.csv}")

if __name__ == "__main__":
    main()