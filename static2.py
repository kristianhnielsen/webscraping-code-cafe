import requests
import bs4


response = requests.get("https://oakharborwebdesigns.com/blog/")
soup = bs4.BeautifulSoup(response.text, "html.parser")
# print(soup.title)

div = soup.find("div", class_="main-content")
if div is not None:
    for blog_post in div.find_all("article"):
        post_title = blog_post.find("h2", class_="blog-h1")
        if post_title is not None:
            print(post_title.get_text(strip=True))
