import imaplib
import smtplib
import email
from email.mime.text import MIMEText
from email.header import decode_header
import config

def get_unread_emails():
    """Connects to IMAP and retrieves unread emails."""
    try:
        # connect to the server
        mail = imaplib.IMAP4_SSL(config.IMAP_SERVER)
        mail.login(config.EMAIL_ADDRESS, config.EMAIL_PASSWORD)
        
        # select the mailbox (in this case, the inbox)
        mail.select("inbox")
        
        # search for Unseen emails
        status, messages = mail.search(None, "UNSEEN")
        
        email_ids = messages[0].split()
        
        emails = []
        
        for email_id in email_ids:
            # fetch the email by ID
            res, msg = mail.fetch(email_id, "(RFC822)")
            for response in msg:
                if isinstance(response, tuple):
                    # parse a bytes email into a message object
                    msg = email.message_from_bytes(response[1])
                    
                    # decode the email subject
                    subject_header = msg["Subject"]
                    if subject_header:
                        subject, encoding = decode_header(subject_header)[0]
                        if isinstance(subject, bytes):
                            # if it's a bytes, decode to str
                            subject = subject.decode(encoding if encoding else "utf-8")
                    else:
                        subject = "(No Subject)"
                        
                    # decode email sender
                    from_header = msg.get("From")
                    if from_header:
                        from_, encoding = decode_header(from_header)[0]
                        if isinstance(from_, bytes):
                            from_ = from_.decode(encoding if encoding else "utf-8")
                    else:
                        from_ = "Unknown Sender"
                    
                    print(f"Subject: {subject}, From: {from_}")
                    
                    emails.append({
                        "id": email_id,
                        "subject": subject,
                        "from": from_,
                        "raw_msg": msg
                    })
        
        mail.close()
        mail.logout()
        return emails
        
    except Exception as e:
        print(f"Error checking emails: {e}")
        return []

def send_ooo_reply(to_email):
    """Sends an OOO reply to the specified address."""
    try:
        msg = MIMEText("I am currently out of the office and will reply when I return.")
        msg["Subject"] = "Out of Office Reply"
        msg["From"] = config.EMAIL_ADDRESS
        msg["To"] = to_email
        
        with smtplib.SMTP(config.SMTP_SERVER, config.SMTP_PORT) as server:
            server.starttls()
            server.login(config.EMAIL_ADDRESS, config.EMAIL_PASSWORD)
            server.sendmail(config.EMAIL_ADDRESS, to_email, msg.as_string())
            print(f"Sent OOO reply to {to_email}")
            
    except Exception as e:
        print(f"Error sending reply: {e}")
