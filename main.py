import random
import pandas as pd
import datetime as dt
import smtplib
from dotenv import load_dotenv
import os

load_dotenv()

PLACEHOLDER = "[NAME]"

me_email = os.getenv("EMAIL")
passwd = os.getenv("PASSWORD")

now = dt.datetime.now()
b_month = now.month
b_day = now.day
today = (b_month,b_day)

data = pd.read_csv("birthdays.csv")
df = data.to_dict(orient="records")
birthday_dict = {(row["month"], row["day"]): row for (index,row) in data.iterrows()}


if today in birthday_dict:
    file_path = f"./letter_templates/letter_{random.randint(1,3)}.txt"
    b_person = birthday_dict[today]
    with open(file_path) as letter:
        lt = letter.read()
        new_ltter = lt.replace(PLACEHOLDER, b_person["name"])
    with smtplib.SMTP("smtp.gmail.com") as connection:
        # Makes connection secure
        connection.starttls()
        connection.login(user=me_email, password=passwd)
        connection.sendmail(
        from_addr=me_email,
        to_addrs=b_person["email"],
        msg=f"Subject:Happy Birthday!\n\n{new_ltter}")





