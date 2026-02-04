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

#SMTP SSL connection
with smtplib.SMTP_SSL("smtplib.gmail.com", 465) as server:
    server.login("theaditisharma12@gmail.com", "YOUR_APP_PASSWORD_HERE_PASTE") #App password is not hardcoded for security reasons
    server.send_message(msg)
    
import os
password =os.getenv("EMAIL_APP_PASSWORD_PASTE")

message = "Aditi Sharma Batch 39 C"
message_bytes = message.encode("utf-8")
encoded_bytes = base64.b64encode(message_bytes)
encoded_message = encoded_bytes.decode("utf-8")

decoded_bytes = base64.b64decode(encoded_message)
decoded_message = decoded_bytes.decode("utf-8")

print("Original Message:", message)
print("Base64 Encoded Message:", encoded_message)
print("Decoded Message:", decoded_message)

from urllib.parse import quote, unquote
message = "This is URL Encoding by Aditi Sharma"
url_encoded = quote(message)

decoded_message = unquote(url_encoded)

print("Original Message:", message)
print("URL Encoded Message:", url_encoded)
print("Decoded Message:", decoded_message)






