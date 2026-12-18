import webbrowser
import os

# Define the path to your HTML file
html_file_path = "2demofile2.html"

# Check if the HTML file exists
if os.path.isfile(html_file_path):
    # Open the HTML file in the default web browser
    webbrowser.open(html_file_path)
else:
    print(f"Error: The HTML file '{html_file_path}' does not exist.")
