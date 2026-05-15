import requests
from lxml import html
from urllib.parse import urljoin
from db import insert_data

headder ={
   "User-Agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36"
}

url="https://www.harrisfarm.com.au/"
all_catagary = []

response=requests.get(url,headers=headder)

tree = html.fromstring(response.text)

# products = tree.xpath("//body//ul//li")

products = tree.xpath("//div[@class ='sidebar_menu']/li/a")



for p in products:

    category_link = p.xpath(".//@href")
    if not category_link:
        continue
    full_link=urljoin(url,category_link[0])
    # print(full_link)
    
    category_name = p.xpath(".//span/text()")
    
    if not category_name:
       continue
    category_name = category_name[0].strip()
    # print(category_name)

    all_catagary.append({
    "category_name": category_name,
    "category_link": full_link
    })
# print(all_catagary)


for data in all_catagary:
    insert_data(data)
   


