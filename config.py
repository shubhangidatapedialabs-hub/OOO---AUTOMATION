import os
import dotenv

dotenv.load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
IMAP_SERVER = os.getenv("IMAP_SERVER", "imap.gmail.com")
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))

if not EMAIL_ADDRESS or not EMAIL_PASSWORD:
    raise ValueError("Missing EMAIL_ADDRESS or EMAIL_PASSWORD in environment variables. Please check your .env file.")
