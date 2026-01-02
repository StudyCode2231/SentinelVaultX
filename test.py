import os
from dotenv import load_dotenv
import smtplib
from email.mime.text import MIMEText
from twilio.rest import Client

# Load environment variables
load_dotenv(override=True)

# Print loaded credentials (masked)
print("=" * 50)
print("CHECKING ENVIRONMENT VARIABLES")
print("=" * 50)

EMAIL_SENDER = os.getenv("EMAIL_SENDER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")

print(f"EMAIL_SENDER: {EMAIL_SENDER if EMAIL_SENDER else '❌ NOT SET'}")
print(f"EMAIL_PASSWORD: {'✓ SET' if EMAIL_PASSWORD else '❌ NOT SET'}")
print(f"TWILIO_ACCOUNT_SID: {TWILIO_ACCOUNT_SID[:10] + '...' if TWILIO_ACCOUNT_SID else '❌ NOT SET'}")
print(f"TWILIO_AUTH_TOKEN: {'✓ SET' if TWILIO_AUTH_TOKEN else '❌ NOT SET'}")
print(f"TWILIO_PHONE_NUMBER: {TWILIO_PHONE_NUMBER if TWILIO_PHONE_NUMBER else '❌ NOT SET'}")
print()

# Test Email
print("=" * 50)
print("TESTING EMAIL")
print("=" * 50)
try:
    msg = MIMEText("This is a test email from your ATM security system.")
    msg["Subject"] = "🧪 Test Email - ATM Security"
    msg["From"] = EMAIL_SENDER
    msg["To"] = "manthangfs@gmail.com"

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.set_debuglevel(1)  # Show detailed SMTP conversation
    server.starttls()
    print("[INFO] Attempting to login to Gmail...")
    server.login(EMAIL_SENDER, EMAIL_PASSWORD)
    print("[INFO] Login successful! Sending email...")
    server.sendmail(EMAIL_SENDER, "manthangfs@gmail.com", msg.as_string())
    server.quit()
    print("✅ EMAIL SENT SUCCESSFULLY!")
except Exception as e:
    print(f"❌ EMAIL FAILED!")
    print(f"Error type: {type(e).__name__}")
    print(f"Error message: {str(e)}")
    import traceback
    traceback.print_exc()

print()

# Test SMS
print("=" * 50)
print("TESTING SMS")
print("=" * 50)
try:
    client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    message = client.messages.create(
        body="🧪 This is a test SMS from your ATM security system.",
        from_=TWILIO_PHONE_NUMBER,
        to="+919540991600"
    )
    print(f"✅ SMS SENT SUCCESSFULLY!")
    print(f"Message SID: {message.sid}")
except Exception as e:
    print(f"❌ SMS FAILED!")
    print(f"Error type: {type(e).__name__}")
    print(f"Error message: {str(e)}")
    import traceback
    traceback.print_exc()

print()
print("=" * 50)
print("TEST COMPLETE")
print("=" * 50)