# ---------------------------
# Data Scraper Application
# ---------------------------

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

# Function to fetch HTML content
def get_html(url):
    try:
        response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print("Error fetching URL:", e)
        return None

# Function to parse data (example: quotes.toscrape.com)
def scrape_quotes(base_url, pages=3):
    data = []
    for page in range(1, pages+1):
        print(f"Scraping page {page}...")
        url = f"{base_url}/page/{page}/"
        html = get_html(url)
        if not html:
            continue
        
        soup = BeautifulSoup(html, "html.parser")
        quotes = soup.find_all("div", class_="quote")

        for q in quotes:
            text = q.find("span", class_="text").get_text(strip=True)
            author = q.find("small", class_="author").get_text(strip=True)
            tags = [tag.get_text(strip=True) for tag in q.find_all("a", class_="tag")]
            
            data.append({
                "Quote": text,
                "Author": author,
                "Tags": ", ".join(tags)
            })

        time.sleep(1)  # Be polite, avoid spamming server
    return data

# Save scraped data
def save_data(data, filename="scraped_data.xlsx"):
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)
    print(f"Data saved to {filename}")

# Main Application
if __name__ == "__main__":
    print("=== Data Scraping Application ===")
    BASE_URL = "http://quotes.toscrape.com"  # You can change this URL to any site
    
    scraped_data = scrape_quotes(BASE_URL, pages=5)
    
    if scraped_data:
        save_data(scraped_data)
    else:
        print("No data scraped!")
