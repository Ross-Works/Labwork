# Create a new file java.txt. Copy the content of python.txt to java.txt but replacing the text python with java.
python_path = r"C:\Users\Acer\Downloads\Python_essay.txt"
java_path = r"C:\Users\Acer\Downloads\java.txt"

with open(python_path, "r") as file:
    content = file.read()

content = content.replace("Python", "Java")
content = content.replace("python", "java")

with open(java_path, "w") as file:
    file.write(content)

with open(java_path, "r") as file:
    print(file.read())