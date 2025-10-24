import smtplib #to send email from mail server to another mail server
from email.message import EmailMessage #module used to create email messages templates
def send_email(to, subject, body):
    server = smtplib.SMTP_SSL('smtp.gmail.com', 465)#smtp server address and port number
    server.login("dhanujay614@gmail.com","pnbd dgzw ijxi xyhe")#login to the email server
    msg = EmailMessage()
    msg['From'] = "dhanujay614@gmail.com" 
    msg['To'] = to
    msg['Subject'] = subject
    msg.set_content(body)
    server.send_message(msg)
    server.close()