from pydantic import functional_validators
import ollama
import requests
from bs4 import BeautifulSoup
def researcher():
    url=input("Enter your url: ")
    r=requests.get(url)
    soup=BeautifulSoup(r.content, 'html.parser')
    
    response=ollama.generate(
        model='qwen2.5-coder:7b',
    prompt="""these is the webscraped content make the content in 
    json formate for better understanding : """+soup.get_text(),
    stream=False
    )
    print(response['response'])


while True:
    researcher()



    


    
