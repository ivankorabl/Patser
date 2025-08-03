import requests
import re
from bs4 import BeautifulSoup

BASE_URL = "https://www.b2b-center.ru"
MARKET_URL = f"{BASE_URL}/market/"


def parse_tenders(limit=10):
    response = requests.get(MARKET_URL)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    rows = soup.select("tr")

    tenders = []

    for row in rows:
        a_tag = row.select_one("a.search-results-title")
        if not a_tag:
            continue  # пропускаем не-тендеры

        link = BASE_URL + a_tag.get("href", "")
        full_title = a_tag.get_text(separator=" ", strip=True)
        match = re.search(r"№\s?(\d+)", full_title)
        number = match.group(1) if match else "N/A"

        desc = a_tag.select_one(".search-results-title-desc")
        title = desc.get_text(strip=True) if desc else ""

        buyer_tag = row.select("td")[1].select_one("a")
        buyer = buyer_tag.get_text(strip=True) if buyer_tag else ""

        tds = row.select("td")
        date_start = tds[2].text.strip() if len(tds) > 2 else ""
        date_end = tds[3].text.strip() if len(tds) > 3 else ""

        tenders.append({
            "number": number,
            "link": link,
            "title": title,
            "buyer": buyer,
            "date_start": date_start,
            "date_end": date_end
        })

        if len(tenders) >= limit:
            break

    return tenders


