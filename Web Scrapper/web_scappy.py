from bs4 import BeautifulSoup
import requests

url = "https://www.newegg.com/global/uk-en/msi-rtx-5070-ti-16g-gaming-trio-oc-geforce-rtx-5070-ti-16gb-graphics-card-triple-fans/p/N82E16814137931"

response = requests.get(url)
doc = BeautifulSoup(response.text, "html.parser")

prices_div = doc.find("div", class_="price-current")
if prices_div:
    price_text = prices_div.get_text(strip=True)
    print(price_text)
else:
    print("Price not found")
