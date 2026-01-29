# email encoding and SMTP demonstration
# importing libraries
import base64
import smtplib
import os
from email.message import EmailMessage
from urllib.parse import quote, unquote

#setting the sender, receiver, subject, and message body
msg = EmailMessage()
msg['From'] = "theaditisharma21@gmail.com"
msg['To'] = "whosaditi1@gmail.com"
msg['Subject'] = "Base64 + SMTP Backend Demo"
msg.set_content("This email shows Base64 encoding with SMTP over TLS.")

with open("sample.pdf", "rb") as file:
    binary_data = file.read()
encoded_data = base64.b64encode(binary_data)
  
msg.add_attachment(
    encoded_data,
    maintype="application",
    subtype="pdf",
    filename="sample.pdf",
    cte = "base64"
)
#getting email password safely from environment variable
password = os.getenv("EMAIL_APP_PASSWORD_PASTE")

#SMTP SSL connection
with smtplib.SMTP_SSL("smtplib.gmail.com", 465) as server:
    server.login("theaditisharma12@gmail.com", "YOUR_APP_PASSWORD_HERE_PASTE") #App password is not hardcoded for security reasons
    server.send_message(msg)
    




