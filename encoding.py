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

#opening a pdf file in binary mode to prepare for enoding
with open("sample.pdf", "rb") as file:
    binary_data = file.read()
#Base64 converts binary data into text format for safe transmission
encoded_data = base64.b64encode(binary_data)
  
#Attaching the Base64 encoded file to the Email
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
#Retrieving email password securely from environment variables
password =os.getenv("EMAIL_APP_PASSWORD_PASTE")


#Base64 encoding converts text into ASCII-safe format
message = "Aditi Sharma Batch 39 C"
#converting string to bytes before encoding
message_bytes = message.encode("utf-8")
#encoding into Base64
encoded_bytes = base64.b64encode(message_bytes)
#Coverting encoded back again into string
encoded_message = encoded_bytes.decode("utf-8")
#converts the Base64 string back into binary data
decoded_bytes = base64.b64decode(encoded_message)
#converts those raw bytes back into human readale string using UTF-8 character encoding.
decoded_message = decoded_bytes.decode("utf-8")
#prints the initial source string before any transformation
print("Original Message:", message)
#prints the message in scrambled, Base64-safe text format
print("Base64 Encoded Message:", encoded_message)
#prints the final result of the decoding process for verification of the message
print("Decoded Message:", decoded_message)

#importing functions to perform URL encoding and decoding
from urllib.parse import quote, unquote
#original message to be URL-encoded
message = "This is URL Encoding by Aditi Sharma"
#encode the message for safe inclusion in URLs
url_encoded = quote(message)
#decode the URL encoded text back to its original readable form
decoded_message = unquote(url_encoded)
#display the original message before decoding
print("Original Message:", message)
#display the URL-encoded version of the message
print("URL Encoded Message:", url_encoded)
#display the decoded message to confirm it matches the original
print("Decoded Message:", decoded_message)
















