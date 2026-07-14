import os

files = [
    r"C:\Users\Acer\Downloads\Python_essay.txt",  
    r"C:\Users\Acer\Downloads\java.txt"              
]

for file in files:
    if os.path.exists(file):
        size_bytes = os.path.getsize(file)    
        size_kb = size_bytes / 1024              
        print(f"{file}: {size_kb:.2f} KB")
    else:
        print(f"{file} not found.")
