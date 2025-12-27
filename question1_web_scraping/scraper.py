import argparse
import json
import time
from urllib.parse import quote_plus

from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def fetch_products(search_term: str):
    encoded_term = quote_plus(search_term)
    url = f"https://mdcomputers.in/?route=product/search&search={encoded_term}"

    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )

    driver.get(url)
    time.sleep(5)  # allow JS to render products

    soup = BeautifulSoup(driver.page_source, "html.parser")
    driver.quit()

    product_cards = soup.select("div.product-grid-item")

    products = []

    for product in product_cards:
        name_tag = product.select_one("h3.product-entities-title a")
        price_tag = product.select_one("span.price")

        name = name_tag.text.strip() if name_tag else "N/A"
        price = price_tag.text.strip() if price_tag else "N/A"
        link = name_tag["href"] if name_tag and name_tag.has_attr("href") else "N/A"

        products.append({
            "name": name,
            "price": price,
            "url": link
        })

    return products


def main():
    parser = argparse.ArgumentParser(
        description="Extract product information from mdcomputers.in"
    )
    parser.add_argument(
        "search_term",
        type=str,
        help="Product search term"
    )
    args = parser.parse_args()

    products = fetch_products(args.search_term)

    output = {
        "search_term": args.search_term,
        "total_results": len(products),
        "products": products
    }

    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
