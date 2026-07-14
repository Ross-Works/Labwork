import csv

data = [
    ["Name", "Number", "Email", "Address"],
    ["Roshan", "9800000001", "roshanchhetri4567@gmail.com", "Butwal"],
    ["Hari", "9800000002", "hari@gmail.com", "Kathmandu"],
    ["Cric", "9800000003", "nitrocric3095@gmail.com", "Pokhara"],
    ["Ram", "9800000004", "ram@gmail.com", "Chitwan"],
    ["Gita", "9800000005", "gita@gmail.com", "Bhairahawa"]
]

with open("users.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)