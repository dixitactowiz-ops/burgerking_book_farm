import requests
from lxml import html
from urllib.parse import urljoin
import json

url="https://books.toscrape.com/"

headers={
    "User-Agent":"Mozilla/5.0"
}

next_page=url

all_books=[]

print(f"Scraping: {next_page}")

response=requests.get(next_page,headers=headers)

tree=html.fromstring(response.text)

products=tree.xpath("//article[contains(@class,'product_pod')]")
print(len(products))
for p in products:

    title=p.xpath(".//h3/a/@title")

    product_url=p.xpath('.//h3/a/@href')
    # print(product_url)
    price=p.xpath(".//p[contains(@class,'price_color')]/text()")

    stock=p.xpath(".//p[contains(@class,'instock')]/text()")

    img=p.xpath(".//img/@src")

    # print(next_page)
    full_prdUrl=urljoin(next_page,product_url[0])
    print(full_prdUrl)

    full_imgUrl=urljoin(next_page,img[0])

    book_data={
        "title":title[0],
        "product_url":full_prdUrl,
        "price":price[0],
        "stock":"".join(stock).strip(),
        "imageUrl":full_imgUrl
        }
    all_books.append(book_data)

    next_btn=tree.xpath("//li[contains(@class,'next')]/a/@href")

    if next_btn:
        next_pag=urljoin(next_page,next_btn[0])
    else:
        next_pag=None

print("Total Books:", len(all_books))

# for book in all_books:
#     print(book)




with open("books.json", "w", encoding="utf-8") as f:
    json.dump(all_books, f, indent=4, ensure_ascii=False)