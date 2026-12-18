from bs4 import BeautifulSoup

# Load the saved HTML source code
with open('demofile2.html', 'r', encoding='utf-8') as file:
    html_source = file.read()
print("suc1")    
# Parse the HTML using BeautifulSoup
soup = BeautifulSoup(html_source, 'html.parser')
print("suc2") 
# Find the <head> tag and create a new <meta> tag
head_tag = soup.find('head')
if head_tag:
    new_meta_tag = soup.new_tag('meta', charset='UTF-8')
    head_tag.insert(0, new_meta_tag)
print("suc3") 
# Create a custom header
custom_header = soup.new_tag('header')
custom_header.append('This is a custom header for your web page.')
print("suc4") 
# Insert the custom header into the <body> tag
body_tag = soup.find('body')
if body_tag:
    body_tag.insert(0, custom_header)
print("suc5") 
# Generate the modified HTML code
new_html = soup.prettify()
print("suc6") 
# Save the modified HTML code to a new file
with open('modified_page.html', 'w', encoding='utf-8') as file:
    file.write(new_html)
print("suc7") 
print('Custom header added and saved as modified_page.html')
print("suc8") 