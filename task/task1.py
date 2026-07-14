
import requests
from bs4 import BeautifulSoup
import csv
from mailerpy import Mailer

table_id = "flightInfo"
URL = "https://yetiairlines.com/flight-status"

response = requests.get(URL)
print(response)

response_text = response.text

soup = BeautifulSoup(response_text, "html.parser")
table_data = soup.find("table", {"id": table_id})

def parse_table(table_html):
    parsed_data = []
    table_rows = table_html.find_all("tr")

    for row in table_rows:
        records = row.find_all(["td", "th"])
        parsed_row = []

        for cell_record in records:
            parsed_row.append(cell_record.get_text(strip=True))

        parsed_data.append(parsed_row)

    return parsed_data

parsed_info = parse_table(table_data)

print(parsed_info)

with open("file_status.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(parsed_info)

print("CSV file saved successfully.")

password = "eals rylh uxuo biwy"

my_mailer = Mailer(
    "smtp.gmail.com",
    587,
    "chhetriroshan10@gmail.com",
    password
)

receiver = [
    "contact@sapkotarabindra.com.np"
]

subject = "Flight Status CSV"

body = """
Hello,

Please find the attached Flight Status CSV file.

Thank You.
"""

attachment = ["file_status.csv"]

my_mailer.send_mail(
    receiver,
    subject,
    body,
    attachments=attachment
)
print("Mail sent successfully.")