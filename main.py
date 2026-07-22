##################### Extra Hard Starting Project ######################
password="edqbkxyddsbxbyce"
my_email = "sathishrio19@gmail.com"

import smtplib
import datetime as dt
import pandas
import random

now = dt.datetime.now()
year = now.year
month = now.month
date = now.day
today_tuple = (month, date)

data = pandas.read_csv("birthdays.csv")

birthday_dict = {(value.month, value.day):value for (key,value) in data.iterrows()}

if today_tuple in birthday_dict:
    birthday_person = birthday_dict[today_tuple]
    file_path = f"letter_templates/letter_{random.randint(1,3)}.txt"
    with open(file_path) as letter_file:
        contents = letter_file.read()
        contents = contents.replace("[NAME]", birthday_person["name"])

    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs=birthday_person["email"],
            msg=f"Subject: I am sorry\n\n{contents}"
        )



