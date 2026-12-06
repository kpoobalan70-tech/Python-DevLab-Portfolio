"""Beginner web scraper for headlines and quotes.
Use only websites that permit automated access; respect their terms and robots.txt.
"""
import json
import requests
from bs4 import BeautifulSoup
from datetime import datetime
from pathlib import Path

DEFAULT_URL = "https://quotes.toscrape.com/"

def scrape_quotes(url):
    headers = {"User-Agent": "StudentLearningProject/1.0 (educational scraper)"}
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    results = []
    for item in soup.select(".quote"):
        quote = item.select_one(".text")
        author = item.select_one(".author")
        tags = [tag.get_text(strip=True) for tag in item.select(".tags .tag")]
        if quote:
            results.append({
                "quote": quote.get_text(" ", strip=True),
                "author": author.get_text(strip=True) if author else "Unknown",
                "tags": tags
            })
    return results

def save_results(results):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    txt_path = Path(f"quotes_{timestamp}.txt")
    json_path = Path(f"quotes_{timestamp}.json")
    with txt_path.open("w", encoding="utf-8") as file:
        for index, item in enumerate(results, 1):
            file.write(f"{index}. {item['quote']}\n")
            file.write(f"   Author: {item['author']}\n")
            file.write(f"   Tags: {', '.join(item['tags'])}\n\n")
    json_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Saved:", txt_path)
    print("Saved:", json_path)

def main():
    url = input(f"Website URL (Enter for practice site {DEFAULT_URL}): ").strip() or DEFAULT_URL
    if not url.startswith(("https://", "http://")):
        print("Please enter a valid http or https URL.")
        return
    try:
        print("Downloading page...")
        results = scrape_quotes(url)
        if not results:
            print("No quote elements found. This example expects a page with quote cards.")
            print("Try the default practice website.")
            return
        print(f"\nFound {len(results)} quotes.")
        for item in results[:5]:
            print(f"- {item['quote']} — {item['author']}")
        save_results(results)
    except requests.RequestException as error:
        print("Request failed:", error)
    except Exception as error:
        print("Could not process page:", error)

if __name__ == "__main__":
    main()
