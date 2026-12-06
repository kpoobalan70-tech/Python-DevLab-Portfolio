# Project 04 – Web Scraper for Headlines & Quotes

## Features
- Downloads a web page using `requests`.
- Parses quote text, author and tags with BeautifulSoup.
- Saves results as clean TXT and JSON files.
- Includes timeout and request error handling.

## Install
```bash
python -m pip install -r requirements.txt
```

## Run
```bash
python main.py
```
Press Enter to use the educational practice site `https://quotes.toscrape.com/`.
This starter scraper is designed for quote-card pages. To scrape headlines from
another site, inspect its HTML and update the CSS selectors in `scrape_quotes()`.
Only scrape sites that allow it; check their terms and robots.txt, avoid excessive
requests, and do not bypass logins or access controls.
