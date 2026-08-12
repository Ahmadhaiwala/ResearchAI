# pyrefly: ignore [missing-import]
from bs4 import BeautifulSoup
import requests
while True:
    url=input("Enter your url: ")
    r=requests.get(url)
    soup=BeautifulSoup(r.content, 'html.parser')
    print(soup.title)
    print(soup.h1)


    


