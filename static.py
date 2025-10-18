import requests
import bs4


response = requests.get("https://www.sdu.dk/en")
soup = bs4.BeautifulSoup(response.text, "html.parser")
print(soup.title)

items = soup.find_all("a", class_="card")
for item in items:
    title = item.find("h3")
    if title is not None:
        print(f"Title: {title.get_text(strip=True)}")
        print(f"Link: https://www.sdu.dk{item['href']}")
        r = requests.get(f"https://www.sdu.dk{item['href']}")
        item_soup = bs4.BeautifulSoup(r.text, "html.parser")
        body = item_soup.find("article", class_="feature")
        if body is not None:
            print(f"Body: {body.get_text(strip=True)[0:100]}...")
        print("-" * 40)

        # Task: find and print the date that each article was last updated
        # updated = item_soup.find("div", class_="last-updated")
        # if updated is not None:
        #     print(f"Last Updated: {updated.get_text(strip=True)}")
