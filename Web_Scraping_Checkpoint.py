### IFEANYI EGENTI

print("="*50)
print("IFEANYI'S Scraping Tool")
print("="*50)

from bs4 import BeautifulSoup
import requests


##Question 1: Write a function to Get and parse html content from a Wikipedia page.
# FUNCTION 1:
def get_html(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    page = requests.get(url, headers=headers)
    status = page.status_code
    soup = BeautifulSoup(page.content, "html.parser")
    return status, soup

##Question 2: Write a function to Extract article title.
# FUNCTION 2:
def get_title(soup):
    title = soup.title.string
    return title

##Question 3: Write a function to Extract article text for each paragraph with their respective headings. Map those headings to their respective paragraphs in the dictionary.
# FUNCTION 3:
def get_text(soup):
    article_text = {}
    content = soup.find("div", id="mw-content-text")

    if content is None:
        return "Could not find main content div"

    current_heading = "Introduction"
    paragraphs = []

    for element in content.find_all(["h2", "p"]):
        if element.name == "h2":
            if paragraphs:
                article_text[current_heading] = " ".join(paragraphs)
            current_heading = element.get_text(strip=True)
            paragraphs = []
        elif element.name == "p":
            text = element.get_text(strip=True)
            if text:
                paragraphs.append(text)

    if paragraphs:
        article_text[current_heading] = " ".join(paragraphs)

    return article_text

##Question 4: Write a function to collect every link that redirects to another Wikipedia page.
# FUNCTION 4:
def get_links(soup):
    links = []
    for a_tag in soup.find_all("a", href=True):
        href = a_tag["href"]
        if href.startswith("/wiki/") and ":" not in href:
            full_link = "https://en.wikipedia.org" + href
            if full_link not in links:
                links.append(full_link)
    return links

##Question 5: Wrap all the previous functions into a single function that takes as parameters a Wikipedia link
# FUNCTION 5:
def scrape_wikipedia(url):
    print("-"*50)
    print("Scraping:", url)
    print("-"*50)

    status, soup = get_html(url)
    print("Status code:", status)

    print("\n--- TITLE ---")
    title = get_title(soup)
    print(title)

    print("\n--- ARTICLE TEXT ---")
    text = get_text(soup)
    for heading, content in text.items():
        print(f"\n[{heading}]")
        print(content[:300])

    print("\n--- INTERNAL LINKS ---")
    links = get_links(soup)
    for link in links[:10]:
        print(link)

    return {
        "status": status,
        "title": title,
        "text": text,
        "links": links
    }

##Question 6: Test the last function on a Wikipedia page of your choice.
# FUNCTION 6:
url = input("Enter target url: ")
print()
result = scrape_wikipedia(url)