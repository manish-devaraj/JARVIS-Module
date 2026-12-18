from bs4 import BeautifulSoup

# Load the saved HTML source code
with open('D:\CODING_WORKS\PYTHON_WORK\J.A.R.V.I.S-MODULE\web_Scrabing\demofile3.html', 'r', encoding='utf-8') as file:
    html_source = file.read()

# Parse the HTML using BeautifulSoup
soup = BeautifulSoup(html_source, 'html.parser')

# Define your layout changes
# For example, let's swap the positions of the first two paragraphs in the <body>

# Find the paragraphs you want to rearrange
paragraphs = soup.find_all('p')

if len(paragraphs) >= 2:
    # Swap the positions of the first two paragraphs
    paragraphs[0], paragraphs[1] = paragraphs[1], paragraphs[0]

# Generate the modified HTML code
new_html = soup.prettify()

# Save the modified HTML code to a new file
with open('modified_layout.html', 'w', encoding='utf-8') as file:
    file.write(new_html)

print('Layout changes applied and saved as modified_layout.html')
