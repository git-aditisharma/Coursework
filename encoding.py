# email encoding and SMTP demonstration
# importing libraries
import base64
import smtplib
from email.message import EmailMessage

#setting the sender, receiver, subject, and message body
msg = EmailMessage()
msg['From'] = "theaditisharma21@gmail.com"
msg['To'] = "whosaditi1@gmail.com"
msg['Subject'] = "Base64 + SMTP Backend Demo"
msg.set_content("This email shows Base64 encoding with SMTP over TLS.")

#pdf reading logic
with open("sample.pdf", "rb") as file:
    binary_data = file.read()

encoded_data = base64.b64encode(binary_data)

#attaching pdf to email
msg.add_attachment(
    binary_data,
    maintype="application",
    subtype="pdf",
    filename="sample.pdf",
)

#SMTP SSL connection
with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login("theaditisharma21@gmail.com", "rhbhuckcxecyrzwq") 
    server.send_message(msg)
