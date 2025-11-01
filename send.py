#!/usr/bin/env python3
"""
Minimal test: send an email to the local SMTP server.
Should work 100% with your local server on 127.0.0.1:2525
"""

import smtplib
from email.message import EmailMessage

SMTP_HOST = "127.0.0.1"
SMTP_PORT = 2525

msg = EmailMessage()
msg['From'] = 'me@local'
msg['To'] = 'you@local'
msg['Subject'] = 'Test Email'
msg.set_content('Hel2222lo! This is a test message sent to the local mail server.')

try:
    print(f"Connecting to SMTP {SMTP_HOST}:{SMTP_PORT} ...")
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=10) as smtp:
        smtp.ehlo()  # perform handshake
        smtp.send_message(msg)
    print("✅ Message sent successfully!")
except Exception as e:
    print("❌ Failed to send message:")
    print(e)
