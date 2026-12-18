import os

# Replace 'file.txt' with the name of the file you want to find the path for
file_name = 'demofile2.html'

# Use the os.path.abspath() function to get the absolute path of the file
file_path = os.path.abspath(file_name)

# Print the file path
print(f"The path of '{file_name}' is: {file_path}")
