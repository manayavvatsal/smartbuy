import requests
from bs4 import BeautifulSoup

def scrape_amazon(category="books"):
    base_url = "https://www.amazon.in/s"
    params = {"k": category}
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
    }

    products = []
    response = requests.get(base_url, params=params, headers=headers)
    if response.status_code != 200:
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    items = soup.select("[data-component-type='s-search-result']")

    for item in items[:5]:  # limit for demo
        title = item.select_one("h2 a span")
        price = item.select_one(".a-price-whole")

        if title and price:
            products.append({
                "platform": "Amazon",
                "product_id": title.text[:10],
                "title": title.text.strip(),
                "category": category,
                "price": float(price.text.replace(",", "").replace("₹", "")) if price else 0,
                "image_url": "",
                "product_link": "https://www.amazon.in" + item.select_one("h2 a")["href"],
                "description": "",
                "reviews": []
            })
    return products
