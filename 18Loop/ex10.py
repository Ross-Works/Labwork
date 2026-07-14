# Write function that accepts string from user and returns a dictionary for occurrences of a character in it. Ex: apple => {'a': 1, 'p': 2, 'l': 1, 'e': 1}.
def count_chars(text):
    result = {}
    for ch in text:
        if ch in result:
            result[ch] = result[ch] + 1
        else:
            result[ch] = 1
    return result

word = input("Enter a string: ")
print(count_chars(word))