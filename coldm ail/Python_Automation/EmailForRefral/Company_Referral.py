import argparse
import smtplib
from email.message import EmailMessage
import time
import csv
import os
import random
from dotenv import load_dotenv


# load credentials
load_dotenv()
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD")

COMPANY_NAME = "Uber"
ROLE_NAME = "2026 Software Engineering Internship, India"
JOB_ID = "147759"

SUBJECT = f"Referral Request – {ROLE_NAME} | Job ID: {JOB_ID} – {COMPANY_NAME}"

def build_body(gender):
    if gender.upper() == "M":
        salutation = "Sir"
    elif gender.upper() == "F":
        salutation = "Mam"
    else:
        salutation = "Sir/Mam"

    return f"""\
<html>
<body style="color:black; font-family:Arial, sans-serif; font-size:14px;">
<p>Dear {salutation},</p>

<p>I hope you’re doing well. I’m writing to request your referral for the <b>{ROLE_NAME}</b> role at <b>{COMPANY_NAME}</b> (Job ID: <b>{JOB_ID}</b>).</p>

<p>I am a <b>B.Tech ECE student at IIIT Una</b> with recent experience at <b>EY as a Software Development & Testing Intern</b> and at <b>AP Health and Wellness Private Limited as a Full Stack Developer Intern</b>.</p>

<p><b>Core Skills:</b> C++, JavaScript, Python, React.js, Node.js, Express.js, MongoDB, SQL, TypeScript, OOPs, DSA, System Design, Operating Systems, Databases, Computer Networks.</p>

<p><b>Key Projects:</b><br>
- <b>Sethi Hospital</b> (Freelance, MERN + TypeScript) – Architected a scalable doctor panel with appointment scheduling and content management.<br>
- <b>AR Dressing Room</b> – Real-time virtual try-on using OpenCV & MediaPipe, boosting engagement by 60%.<br>
- <b>IIIT Una Official Website</b> – Designed and deployed the official website of IIIT Una, reducing update time by 60% with a responsive, user-friendly system.<br>
</p>

<p><b>Problem-Solving & Coding Achievements:</b> 1000+ problems solved | LeetCode 1663 (Top 16%) | CodeChef 2★ | Hacktoberfest 2024 contributor.</p>

<p><b>Profiles:</b><br>
LinkedIn – <a href="https://www.linkedin.com/in/rachitjain2003">linkedin.com/in/rachitjain2003</a><br>
📄 Resume – <a href="https://drive.google.com/file/d/1aT4wWt-MNg7gfXBiW7def6AnEDYzbIoY/view">View Resume</a><br>
Portfolio – <a href="https://rachitjain-31.vercel.app/">rachitjain-31</a><br>
</p>

<p>Thank you for your time and consideration. I would be truly grateful if you could refer me for this role.</p>

<p>Best regards,<br>
<b>Rachit Jain</b><br>
📞 +91-8003882854 | ✉️ rachitjainjaipur@gmail.com</p>
</body>
</html>
"""

def send_email(receiver_email, gender, dry_run=False):
    msg = EmailMessage()
    msg["From"] = SENDER_EMAIL
    msg["To"] = receiver_email
    msg["Subject"] = SUBJECT
    msg.add_alternative(build_body(gender), subtype="html")

    if dry_run:
        print(f"[DRY-RUN] Would send email to {receiver_email} (gender={gender})")
        return

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.send_message(msg)
            print(f"✅ Email sent to {receiver_email}")
    except Exception as e:
        print(f"❌ Failed to send email to {receiver_email}: {e}")


def main():
    parser = argparse.ArgumentParser(description="Send referral emails from CSV with Email and Gender columns")
    parser.add_argument("--csv", default="mail.csv", help="Path to CSV file containing Email,Gender headers")
    parser.add_argument("--dry-run", action="store_true", help="Print emails instead of sending")
    args = parser.parse_args()

    if not args.dry_run and (not SENDER_EMAIL or not SENDER_PASSWORD):
        print("Error: SENDER_EMAIL and SENDER_PASSWORD must be set in a .env file (or use --dry-run).")
        return

    try:
        with open(args.csv, newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                email = row.get("Email", "").strip()
                gender = row.get("Gender", "").strip()
                if not email:
                    continue
                send_email(email, gender, dry_run=args.dry_run)
                delay = random.randint(30, 90)
                print(f"⏳ Waiting {delay} seconds before next email...")
                time.sleep(delay)
    except FileNotFoundError:
        print(f"Error: CSV file not found: {args.csv}")


if __name__ == "__main__":
    main()
