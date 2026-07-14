# Read file nobel_prize_speech.txt and display most repeated word on it.
file_path = r'C:\Users\Acer\Downloads\nobel_prize_speech.txt'
with open(file_path, 'r') as file_obj:   
    content = file_obj.read()           

print(content)
content_lower = content.lower().replace(",", "").replace(".", "")

words_list = content_lower.split()
print(words_list)

most_repeated_word = ""
most_repeated_count = 0

for word in words_list:
    occurrence = words_list.count(word)
    if occurrence > most_repeated_count:
        most_repeated_count = occurrence
        most_repeated_word = word

print(most_repeated_word)
print(most_repeated_count)