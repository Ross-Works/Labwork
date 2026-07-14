# Create a text file python.txt on your desktop and write short essay about python on it.
# Open this file python.txt. Add text I will learn Error Handling Next at end

path = r"C:\Users\Acer\Downloads\Python_essay.txt"
with open(path, "a") as file:
    file.write("I will learn Error Handling Next")

with open(path, "r") as file:
    content = file.read()
print(content)