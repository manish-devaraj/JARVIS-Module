import pygetwindow as gw
import pyperclip
import pyautogui
import time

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
    else:
        print("No browser window found.")

if __name__ == "__main__":
    get_browser_url()
