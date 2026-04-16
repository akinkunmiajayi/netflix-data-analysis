# ============================================================
# TASK 1: Web Scraping
# Source: quotes.toscrape.com (a public site built for scraping)
# Intern: Anointing Akinkunmi Ajayi
# Internship: CodeAlpha Data Analytics
# ============================================================

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import os

# ============================================================
# STEP 1: SETUP
# ============================================================

BASE_URL = 'https://quotes.toscrape.com/page/{}/'

HEADERS = {
    'User-Agent': (
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
        'AppleWebKit/537.36 (KHTML, like Gecko) '
        'Chrome/120.0.0.0 Safari/537.36'
    )
}

print("=" * 55)
print("       WEB SCRAPING — QUOTES.TOSCRAPE.COM")
print("=" * 55)
print("\n🌐 Target site  : https://quotes.toscrape.com")
print("📦 Data to scrape: Quotes, Authors, Tags")
print("📄 Pages to scrape: 10 pages (~100 quotes)\n")


# ============================================================
# STEP 2: SCRAPE THE DATA
# ============================================================

all_quotes = []  # This list will hold all the scraped data
page = 1

while page <= 10:
    url = BASE_URL.format(page)
    print(f"🔍 Scraping page {page}: {url}")

    try:
        response = requests.get(url, headers=HEADERS, timeout=10)

        # Check if request was successful
        if response.status_code != 200:
            print(f"   ⚠️  Page {page} returned status {response.status_code}. Skipping.")
            page += 1
            continue

        soup = BeautifulSoup(response.text, 'html.parser')

        # Find all quote blocks on the page
        quote_blocks = soup.find_all('div', class_='quote')

        # If no quotes found, we've reached the last page
        if not quote_blocks:
            print("   ✅ No more pages found. Scraping complete.")
            break

        # Loop through each quote block and extract data
        for block in quote_blocks:
            quote_text   = block.find('span', class_='text').text.strip()
            author_name  = block.find('small', class_='author').text.strip()
            tags         = [tag.text for tag in block.find_all('a', class_='tag')]
            tags_str     = ', '.join(tags)  # Join tags into one string

            all_quotes.append({
                'quote': quote_text,
                'author': author_name,
                'tags': tags_str
            })

        print(f"   ✅ {len(quote_blocks)} quotes scraped from page {page}.")

    except requests.exceptions.ConnectionError:
        print(f"   ❌ Could not connect to {url}. Check your internet connection.")
        break
    except requests.exceptions.Timeout:
        print(f"   ❌ Request timed out on page {page}.")
        break
    except Exception as e:
        print(f"   ❌ Unexpected error on page {page}: {e}")
        break

    page += 1
    time.sleep(1)  # Be polite — wait 1 second between requests


# ============================================================
# STEP 3: SAVE TO CSV
# ============================================================

print(f"\n📊 Total quotes scraped: {len(all_quotes)}")

if all_quotes:
    df = pd.DataFrame(all_quotes)

    # Save CSV in the same folder as this script
    save_dir = os.path.dirname(os.path.abspath(__file__))
    save_path = os.path.join(save_dir, 'scraped_quotes.csv')
    df.to_csv(save_path, index=False, encoding='utf-8')

    print(f"✅ Data saved to: {save_path}")

    # ============================================================
    # STEP 4: QUICK PREVIEW OF THE DATA
    # ============================================================

    print("\n" + "=" * 55)
    print("         PREVIEW OF SCRAPED DATA")
    print("=" * 55)
    print(df.head(10).to_string(index=False))

    print("\n" + "=" * 55)
    print("         BASIC ANALYSIS")
    print("=" * 55)

    print(f"\n📌 Total Quotes Collected : {len(df)}")
    print(f"📌 Unique Authors         : {df['author'].nunique()}")

    print(f"\n📌 Top 5 Most Quoted Authors:")
    print(df['author'].value_counts().head(5).to_string())

    # Flatten all tags and count them
    all_tags = df['tags'].str.split(', ').explode()
    all_tags = all_tags[all_tags != '']  # Remove empty tags
    print(f"\n📌 Top 10 Most Common Tags:")
    print(all_tags.value_counts().head(10).to_string())

else:
    print("❌ No data was scraped. Please check your internet connection and try again.")

print("\n" + "=" * 55)
print("   TASK 1 COMPLETE — Data saved to scraped_quotes.csv")
print("=" * 55)