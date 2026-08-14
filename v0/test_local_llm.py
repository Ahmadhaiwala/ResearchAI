from pydantic import functional_serializers
from pydantic import functional_validators
import ollama
import requests
from bs4 import BeautifulSoup

def planmaker(data):
    a=ollama.generate(
        model='qwen2.5-coder:7b',
    prompt="""give the plan for searching through the urls to get the most research data and
    statistical data out of these user query"""+data,
    stream=False
    )   
    return a['response']


def web_fetcher(url):
    r=requests.get(url)
    soup=BeautifulSoup(r.content, 'html.parser')
    return soup.get_text()

    
def researcher():
    prompt=input("Enter your query: ")
    print(planmaker(prompt))
    
    
    


while True:
    researcher()


    



    


    
