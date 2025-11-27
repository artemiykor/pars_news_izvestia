import requests
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/127.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}

url = "https://web.archive.org/web/20230903112115/https://iz.ru/news"

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

result = {}

cards = soup.find_all("div", class_="node__cart__item show_views_and_comments")

for card in cards:
    section_tag = card.find("a")
    section = section_tag.text.strip()

    title_tag = card.find("div", class_="node__cart__item__inside__info__title small-title-style1")
    title = title_tag.text.strip()

    tag = card.find("a", class_="node__cart__item__inside")
    link = tag.get("href")[20:]

    if section not in result:
        result[section] = []
    result[section].append({"title": title, "link": link})

print(result)
