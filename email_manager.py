import smtplib

MY_EMAIL = "USE YOUR OWN DATA HERE"
PASSWORD = "USE YOUR OWN DATA HERE"

class EmailManager:
    def __init__(self,coin_name):
        self.message = f"Please add {coin_name} in the app"
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(MY_EMAIL,PASSWORD)
            connection.sendmail(
                from_addr=MY_EMAIL,
                to_addrs="kemyautoparts@gmail.com",
                msg=f"Subject:Email about Coins!\n\n{self.message}"
            )