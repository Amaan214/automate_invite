import smtplib
import datetime as dt
import random

quotes = []
with open("quotes.txt", "r") as file:
    for lines in file:
        lines.strip("")
        quotes.append(lines)

curr_quote = random.choice(quotes)
# print(curr_quote)


now = dt.datetime.now()
day = now.weekday()


me_email = "mnakhtar81@gmail.com"
passwd = "ujtf cyxf wijr krkp"

with smtplib.SMTP("smtp.gmail.com") as connection:
    # Makes connection secure
    connection.starttls()
    connection.login(user=me_email, password=passwd)
    if day == 0:
        connection.sendmail(
            from_addr=me_email,
            to_addrs="f2pscyth@gmail.com",
            msg=f"Subject: Quote of the week\n\n{curr_quote}")

