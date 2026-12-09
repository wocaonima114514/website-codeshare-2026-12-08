import requests
from bs4 import BeautifulSoup as bs
for i in range(29):
    website = f"https://bdebooks.com/en/books/fire-song-by-adam-garnet-jones/read#chapter-{i+1}/"
    content = requests.get(website)
    print(content.paragraph)
