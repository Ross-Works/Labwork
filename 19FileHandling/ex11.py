# Read file election_result.json. Find name of winner, associated party and votes obtained
# frpm here
import json

with open(r"C:\Users\Acer\Downloads\python-advanced-file-handling-dataset\election_result.json", "r", encoding="utf-8") as file:
    data = json.load(file)

winner = data[0]

for candidate in data:
    if candidate["TotalVoteReceived"] > winner["TotalVoteReceived"]:
        winner = candidate

print(f"Winner Name: {winner['CandidateName']}")
print(f"Party: {winner['PoliticalPartyName']}")
print(f"Votes Obtained: {winner['TotalVoteReceived']}")