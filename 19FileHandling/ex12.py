# Read file election_result.json. Find total vote casted and average vote per candidate.
import json

with open(r"C:\Users\Acer\Downloads\python-advanced-file-handling-dataset\election_result.json", "r", encoding="utf-8") as file:
    data = json.load(file)

total_votes = 0

for candidate in data:
    total_votes = total_votes+ candidate["TotalVoteReceived"]

average_votes = total_votes / len(data)

print(f"Total Votes Casted: {total_votes}")
print(f"Average Vote Per Candidate: {average_votes:.2f}")