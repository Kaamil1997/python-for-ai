import requests
from bs4 import BeautifulSoup

url = "http://quotes.toscrape.com"

#Send a request to the website
response = requests.get(url)