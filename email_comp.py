import smtplib
import ssl
from email.message import EmailMessage


class Mailing:

    def __init__(self, sender, key):
        self.sender = sender
        self.passkey = key
        self.message = EmailMessage()
        self.message["Subject"] = "Daily Morning Update"
        self.message["From"] = sender

    def send_mail(self, recipients: list):
        try:
            self.message["To"] = ", ".join(recipients)
            context = ssl.create_default_context()
            with smtplib.SMTP_SSL("smtp.gmail.com", context=context) as server:
                server.login(self.sender, self.passkey)
                server.send_message(self.message, to_addrs=recipients)
                server.quit()
        except:
            print("Error inside send mail")

    # Will take all the data we want from weather api and place it neatly inside
    def update_daily(self):
        m = f"Temp: {'k'}\nCondition: {'j'}\n"
        self.message.set_content(m)
