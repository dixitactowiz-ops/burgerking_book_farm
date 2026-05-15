import requests
from lxml import html
from urllib.parse import urljoin
import json
import re

headder = {
    "User-Agent": "Mozilla/5.0"
}

url = "https://stores.burgerking.in/"

response = requests.get(url, headers=headder)

tree = html.fromstring(response.text)

address = tree.xpath("//div[@class='store-info-box']//ul")

all_category = []

for a in address:

    branch_name = a.xpath(
        ".//div[@class='info-text']//a[@title='Burger King']/text()"
    )

    branch_address = a.xpath(
        ".//li[@class='outlet-address']//div[@class='info-text']//span//text()"
    )

    phone = a.xpath(
        ".//li[@class='outlet-phone']//div[@class='info-text']//a/text()"
    )

    map_link = a.xpath(
        ".//li[@class='outlet-actions']//a[@class='btn btn-map']/@href"
    )

    website = a.xpath(
        ".//li[@class='outlet-actions']//a[@class='btn btn-website']/@href"
    )

  

    full_address = " ".join(
        [i.strip() for i in branch_address if i.strip()]
    )

    pin = ""
    address_only = full_address

    match = re.search(r"(.*?)(\d{6})$", full_address)

    if match:
        address_only = match.group(1).strip(" ,-")
        pin = match.group(2)

    data = {
        "restaurant": branch_name[0].strip() if branch_name else "",
        "address": address_only,
        "pincode": pin,
        "phone": phone[0].strip() if phone else "",
        "map": map_link[0] if map_link else "",
        "website": website[0] if website else ""
    }

    all_category.append(data)

with open("burgerking.json","w",encoding="utf-8") as f:
    json.dump(all_category, f, indent=4)

