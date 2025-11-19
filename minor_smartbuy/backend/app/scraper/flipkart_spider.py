import requests
from bs4 import BeautifulSoup

def scrape_flipkart(category="books"):
    base_url = "https://www.flipkart.com/search"
    params = {"q": category}
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
    }

    products = []
    response = requests.get(base_url, params=params, headers=headers)
    if response.status_code != 200:
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    items = soup.select("._1AtVbE")

    for item in items[:5]:
        title = item.select_one("._4rR01T")
        price = item.select_one("._30jeq3")

        if title and price:
            products.append({
                "platform": "Flipkart",
                "product_id": title.text[:10],
                "title": title.text.strip(),
                "category": category,
                "price": float(price.text.replace(",", "").replace("₹", "")) if price else 0,
                "image_url": "",
                "product_link": "#",
                "description": "",
                "reviews": []
            })
    return products
