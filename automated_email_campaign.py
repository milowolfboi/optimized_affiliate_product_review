# This is a simple automated email campaign script for Gumroad subscribers.
# It uses the smtplib library to send emails.

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email(subject, body, to_email):
    from_email = 'your-email@example.com'
    password = 'your-email-password'
    msg = MIMEMultipart()
    msg['From'] = from_email
    msg['To'] = to_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))
    server = smtplib.SMTP('smtp.example.com', 587)
    server.starttls()
    server.login(from_email, password)
    text = msg.as_string()
    server.sendmail(from_email, to_email, text)
    server.quit()

if __name__ == '__main__':
    # Example usage: send an email to a subscriber
    send_email('Welcome to Our Service!', 'Thank you for subscribing to our product.', 'subscriber@example.com')