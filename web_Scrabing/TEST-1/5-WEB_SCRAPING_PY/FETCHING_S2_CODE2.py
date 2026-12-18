import requests
from bs4 import BeautifulSoup

# URL of the website you want to scrape
url = 'https://www.geeksforgeeks.org/difference-between-beautifulsoup-and-scrapy-crawler/'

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
        # print(source_code)
        
        # Write the source code to a file named "demofile2.html"
        with open("demofile2.html", "w", encoding="utf-8") as f:
            f.write(source_code)
        
        print("Web page source code saved successfully.")
    else:
        print(f"Failed to retrieve the web page. Status code: {response.status_code}")
except Exception as e:
    print(f"An error occurred: {str(e)}")
