from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from datetime import datetime
import json
import time

service = Service("C:/geckodriver/geckodriver.exe")
driver = webdriver.Firefox(service=service)

driver.get("https://www.wired.com")

time.sleep(5)

# scroll to load more content
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(3)

links = driver.find_elements(By.TAG_NAME, "a")

data = []

seen = set()

for link in links:

    try:
        url = link.get_attribute("href")
        title = link.text.strip()

        if not url or not title:
            continue

        if "wired.com" not in url:
            continue

        if url in seen:
            continue

        seen.add(url)

        data.append({
            "title": title,
            "url": url,
            "description": "",
            "author": "",
            "scraped_at": datetime.now().isoformat(),
            "source": "Wired.com"
        })

        if len(data) >= 60:
            break

    except:
        continue

driver.quit()

with open("data/articles.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)

print("Scraping done! Total:", len(data))