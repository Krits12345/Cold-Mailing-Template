# Python_Automation

This small repository contains two simple email automation scripts:

- `ColdEmail/ColdEmail.py` – send the same HTML message to a one-column CSV of email addresses.
- `EmailForRefral/Company_Referral.py` – send a personalized referral request using a CSV with `Email,Gender` headers.

## Setup

```bash
# create & activate a virtual environment
python -m venv venv
# Windows
venv\Scripts\activate

pip install -r requirements.txt
```

Create a `.env` file in the same directory (or parent) containing your SMTP credentials:

```env
SENDER_EMAIL=you@example.com
SENDER_PASSWORD=<smtp-password-or-app-password>
```

> For Gmail use an [app password](https://support.google.com/accounts/answer/185833).

## Usage

Each script accepts an optional `--csv` argument and a `--dry-run` flag.

### ColdEmail

```bash
cd ColdEmail
python ColdEmail.py            # reads mail.csv by default
python ColdEmail.py --csv other.csv
python ColdEmail.py --dry-run   # print instead of sending
```

### Company Referral

```bash
cd EmailForRefral
python Company_Referral.py      # expects mail.csv with Email,Gender
python Company_Referral.py --csv contacts.csv
python Company_Referral.py --dry-run
```

The scripts will pause between messages (5–50s for cold email, 30–90s for referrals) to avoid rate limits.

## Configuration

- Edit the `SUBJECT`, `BODY` or constants in each script to change message content.
- Update `mail.csv` files with your recipient list.
- The referral script uses the `Gender` column for salutations. Use `M`, `F`, or leave blank.

## Improvements

* The current version is minimal — consider adding logging, exception reports, CLI options for subject/body, or integration with other services.

**Use responsibly!** Ensure you have permission to email the addresses in your CSV and avoid spam filters.