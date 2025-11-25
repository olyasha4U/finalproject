

import requests, sqlite3
from bs4 import BeautifulSoup
connection =sqlite3.connect("Final_DB",5)
cur = connection.cursor()
response=requests.get("http://quotes.toscrape.com/")
if response.status_code==200:
    soup=BeautifulSoup(response.text,"html.parser")
    info=soup.find_all("div", class_="quote")
    for i in info:
        quote_text=i.find("span", class_="text").text
        author=i.find("small", class_="author").text