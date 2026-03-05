# Email Encoding & SMTP Demonstration
A Python script that shows the process of Base64 encoding a PDF file and sending an email securely through SMTP over SSL via Gmail.
![Python](https://img.shields.io/badge/Python-3.11.8-3776AB?style=flat&logo=python&logoColor=white)
![VS Code](https://img.shields.io/badge/VS%20Code-Editor-007ACC?style=flat&logo=visualstudiocode&logoColor=white)
![SMTP](https://img.shields.io/badge/Protocol-SMTP-FF6F00?style=flat)

## Overview
This project demonstrates:
- Base64 encoding of binary file data using Python's `base64` module
- Email composition using the `email.message` module
- Secure email transmission using `smtplib` over SSL (port 465)
- PDF attachment handling in outgoing emails
- Real-world simulation of how email clients encode and send files

## Learning Outcomes
- How Base64 encoding converts binary data into transmittable text
- How SMTP protocol works for sending emails programmatically
- Difference between SMTP and SMTP_SSL connections
- How email attachments are encoded and embedded in messages
- How Gmail App Passwords are used for secure authentication

## Features
- Base64 encoding of PDF binary data for safe transmission
- Secure SMTP_SSL connection over port 465
- PDF file attachment support
- Gmail authentication using App Password
- Minimal and readable code structure for easy understanding

## Quick Start

### 1. Clone the Repository
```
git clone https://github.com/git-aditisharma/Encoding.git
cd Encoding
```

### 2. Installation Requirements
All modules used are part of Python's standard library so zero external libraries are needed.

```
python --version  # Make sure Python 3.11.8 is installed
```

### 3. Add Your PDF File

Put the PDF file you want to attach in the same directory as the script and name it:
```
sample.pdf
```

### 4. Run the Script
```bash
python encoding.py
```


## Project Structure
```
Encoding/
├── README.md          # This file
├── LICENSE            # MIT License
├── encoding.py        # Main application script
└── sample.pdf         # Sample PDF file used as attachment
```


## Technical Design

### Modules Used

| Module          | Purpose                                           |
|-----------------|---------------------------------------------------|
| `base64`        | Encodes binary PDF data into Base64 format        |
| `smtplib`       | Handles SMTP connection and email transmission    |
| `email.message` | Constructs the email with headers and attachments |

### Base64 Encoding Flow
```
PDF File (binary) → file.read() → base64.b64encode() → encoded string
```

### Email Transmission Flow
```
EmailMessage object → SMTP_SSL connection → Gmail server (port 465) → Recipient inbox
```

## Working Mechanism
The script starts by creating an 'EmailMessage' object which includes fields for sending and receiving emails and specifying the email subject and body content. The PDF file is opened in binary mode using the "rb" option and its entire binary content is read into computer memory. The function 'base64.b64encode()' takes the binary data as input to create a Base64 encoded output which serves as the standard method for encoding email file attachments. The PDF file gets attached to the email message through the 'add_attachment()' method which requires its main type and sub type to be set as 'application / pdf'. The sender uses an App Password to authenticate after establishing a secure 'SMTP_SSL' connection to Gmail's server through port 465 to transmit his composed message via 'server.send_message(msg)'.

## Usage Instructions

### Step 1: Set Up Gmail App Password

Gmail does not allow regular passwords for programmatic login. You must generate an App Password:

1. Go to your Google Account → Security
2. Enable 2-Step Verification
3. Go to App Passwords and generate one
4. Replace the password in the script with your generated App Password

### Step 2: Update Sender and Receiver

Edit these lines in the script with your own email addresses:
```python
msg['From'] = "your_email@gmail.com"
msg['To'] = "receiver_email@gmail.com"
```

### Step 3: Place Your PDF

Put your PDF file in the same folder as the script and rename it `sample.pdf` or update this line:
```python
with open("sample.pdf", "rb") as file:
```

### Step 4: Run the Script
```bash
python encoding.py
```
## Verification & Testing

### Test Case 1 — Successful Email Delivery

**Condition:** Valid credentials, correct PDF path, active internet connection

**Expected Result:** Script runs without errors and email arrives in recipient inbox with PDF attached

### Test Case 2 — Wrong App Password

**Condition:** Incorrect password entered

**Expected Result:**
```
smtplib.SMTPAuthenticationError: (535, b'5.7.8 Username and Password not accepted')
```

### Test Case 3 — PDF File Not Found

**Condition:** `sample.pdf` does not exist in the directory

**Expected Result:**
```
FileNotFoundError: [Errno 2] No such file or directory: 'sample.pdf'
```

### Test Case 4 — No Internet Connection

**Condition:** Script run without active network

**Expected Result:**
```
ConnectionRefusedError: [Errno 111] Connection refused
```
## Results

| Test Case               | Condition             | Expected Output              |
|-------------------------|-----------------------|------------------------------|
| Valid credentials + PDF | Everything correct    | Email delivered successfully |
| Wrong App Password      | Invalid login         | SMTPAuthenticationError      |
| Missing PDF file        | File not in directory | FileNotFoundError            |
| No internet             | Network unavailable   | ConnectionRefusedError       |

## Key Findings
- Base64 encoding successfully converts binary PDF data into a transmittable format
- SMTP_SSL over port 465 provides an encrypted connection to Gmail
- Gmail App Passwords are required instead of regular account passwords
- All dependencies are from Python's standard library — no pip install needed

## Documentation
- `encoding.py` — Complete self-contained script with inline comments
- `README.md` — Project guide and documentation
- `sample.pdf` — Sample attachment used in the demonstration

## Troubleshooting

### SMTPAuthenticationError

Gmail blocked the login. Make sure you are using an App Password and not your regular Gmail password. Regular passwords no longer work for programmatic access.

### FileNotFoundError

The script cannot find `sample.pdf`. Make sure the PDF file is in the exact same folder as the script and is named correctly.

### ConnectionRefusedError

Check your internet connection. Port 465 must not be blocked by your firewall or network.

### SSL Error

Make sure you are using `SMTP_SSL` and port `465` and not `SMTP` with port `587` which requires a different setup using `starttls()`.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

Aditi Sharma - Initial work and demonstration

## Acknowledgments & References

- Python Software Foundation. *base64 — Base16, Base32, Base64, Base85 Data Encodings.* https://docs.python.org/3/library/base64.html
- Python Software Foundation. *smtplib — SMTP protocol client.* https://docs.python.org/3/library/smtplib.html
- Python Software Foundation. *email.message — Representing an email message.* https://docs.python.org/3/library/email.message.html
- Google. *Sign in with App Passwords.* https://support.google.com/accounts/answer/185833

Last Updated: March 2026
