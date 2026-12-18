import requests
from bs4 import BeautifulSoup
import pygetwindow as gw
import pyperclip
import pyautogui
import time
import webbrowser
import os
HTML_DOCUMENT_NUM=0
def get_browser_url():
    browser_window = None

    # Search for browser window titles
    for window in gw.getWindowsWithTitle("Google Chrome"):  # Change to your browser's title
        browser_window = window
        break

    if browser_window:
        browser_window.activate()
        time.sleep(1)  # Add a small delay to ensure the browser window is active
        
        # Use pyautogui to capture and copy the URL from the address bar
        pyautogui.hotkey("Ctrl", "l")  # Select the URL in the address bar
        pyautogui.hotkey("Ctrl", "c")  # Copy the selected URL
        url = pyperclip.paste()  # Paste the copied URL from the clipboard
        
        print(f"URL copied to clipboard: {url}")
        return url
    else:
        print("No browser window found.")


def HTML_DOCUMENT_NUM():
    # Initialize I to 0
    I = 0

    # Try to read the value of I from a file
    try:
        with open("HTML_DOCUMENT_NUM.txt", "r") as file:
            I = int(file.read())
    except FileNotFoundError:
        # If the file doesn't exist, create it with I = 0
        with open("HTML_DOCUMENT_NUM.txt", "w") as file:
            file.write(str(I))

    # Increment I
    I += 1

    # Write the updated value of I back to the file
    with open("HTML_DOCUMENT_NUM.txt", "w") as file:
        file.write(str(I))


    return I    

    



def copy_source_code(url):

   

    try:
        # Send an HTTP GET request to the URL
        response = requests.get(url)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            # Parse the HTML content of the page using BeautifulSoup
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Extract the source code (HTML) of the website
            source_code = soup.prettify()
            
            # Print or do something with the source code
            print(source_code)
            
            # Write the source code to a file named "demofile2.html"
            i= HTML_DOCUMENT_NUM()
            file_name="demofile"+str(i)+".html"
            with open(file_name, "w", encoding="utf-8") as f:
                f.write(source_code)
            
            print("Web page source code saved successfully in "+file_name+".")
            return file_name
        else:
            print(f"Failed to retrieve the web page. Status code: {response.status_code}")
    except Exception as e:
        print(f"An error occurred: {str(e)}")



def find_path(file_name):
# Replace 'file.txt' with the name of the file you want to find the path for
    # file_name = 'demofile2.html'

    # Use the os.path.abspath() function to get the absolute path of the file
    file_path = os.path.abspath(file_name)

    # Print the file path
    print(f"The path of '{file_name}' is: {file_path}")
    return file_path


def open_html_file(path):

        # Define the path to your HTML file
       

        # Check if the HTML file exists
        if os.path.isfile(path):
            # Open the HTML file in the default web rowser
            webbrowser.open(path)
        else:
            print(f"Error: The HTML file '{path}' does not exist.")







if __name__ == "__main__":
    url=get_browser_url()
    print("1 suc")
    file_name=copy_source_code(url)
    print(file_name)
    print("2 suc")

    file_path=find_path(file_name)
    print("3 suc")

    open_html_file(file_path)
    print("4 suc")
 
    print("completed....")










