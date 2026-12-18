
                               # DATABASE CONNECTION

import requests
from bs4 import BeautifulSoup
import pygetwindow as gw
import pyperclip
import pyautogui
import time
import webbrowser
import os
import mysql.connector



def get_browser_url():
    browser_window = None
    for window in gw.getWindowsWithTitle("Google Chrome"):  
        browser_window = window
        break
    if browser_window:
        browser_window.activate()
        time.sleep(1) 
        pyautogui.hotkey("Ctrl", "l") 
        pyautogui.hotkey("Ctrl", "c") 
        url = pyperclip.paste()  
        print(f"URL copied to clipboard: {url}")
        return url
    else:
        print("No browser window found.")
def HTML_DOCUMENT_NUM():
    I = 0
    try:
        with open("HTML_DOCUMENT_NUM.txt", "r") as file:
            I = int(file.read())
    except FileNotFoundError:
        with open("HTML_DOCUMENT_NUM.txt", "w") as file:
            file.write(str(I))
    I += 1
    with open("HTML_DOCUMENT_NUM.txt", "w") as file:
        file.write(str(I))
    return I    
def copy_source_code(url):
    try:
        response = requests.get(url)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            source_code = soup.prettify()
            print(source_code)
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
    file_path = os.path.abspath(file_name)
    print(f"The path of '{file_name}' is: {file_path}")
    return file_path
def open_html_file(path):
        if os.path.isfile(path):
            webbrowser.open(path)
        else:
            print(f"Error: The HTML file '{path}' does not exist.")
def database_upload(file_name):
    try:
        mydb = mysql.connector.connect(
            host='localhost',
            user='root',
            password='blacky062005',
            auth_plugin='mysql_native_password'
        )
        print("suc 1")

        mycur = mydb.cursor()

        # Use the CREATE DATABASE statement as a single string
        mycur.execute("USE AI_EXP")

        
        mycur.execute('''
            CREATE TABLE IF NOT EXISTS files (
            id INT AUTO_INCREMENT PRIMARY KEY,
            file_name VARCHAR(255) NOT NULL,
            file_data LONGBLOB NOT NULL
        );

        ''')

        print("suc 2 ")

    
        with open(file_name, 'rb') as file:
            file_data = file.read()
        print("suc 3")

        
        mycur.execute('INSERT INTO files (file_name, file_data) VALUES (%s, %s)', (file_name, file_data))

        print("suc 4 ")
        print(" database completed.....")


        mycur.execute("SELECT file_data FROM files ")
        file_data = mycur.fetchone()[0]
        print("suc 5 ")
        
        with open('downloaded_file.txt', 'wb') as file:
            file.write(file_data)
        print("suc 6 ")



        mycur.close()
        mydb.close()
    except mysql.connector.Error as err:
        print(f"An error occurred: {err}")   



if __name__ == "__main__":
    url=get_browser_url()
    print("1 suc")
    file_name=copy_source_code(url)
    print(file_name)
    print("2 suc")

    file_path=find_path(file_name)
    print("3 suc")
    
    database_upload(file_name)
    # open_html_file(file_path)
    # print("4 suc")
 
    # print("completed....")










