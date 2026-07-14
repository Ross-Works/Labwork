# Ask user for a file name in format file.ext. Extract and display file extension from it
file_name = input("Enter file name with extension:")
extension = file_name.split(".")
print(f"The entered file extension is {extension[-1]}")