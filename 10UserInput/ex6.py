# Ask user for a sentence and display number of words in it.
sentence = input("Enter a sentence:")

words = sentence.split()

word_cal = len(words)
print(f"The number of words in the given sentence is {word_cal}")