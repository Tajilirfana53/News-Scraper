import requests
from bs4 import BeautifulSoup
import pandas as pd

# Target website URL (BBC example)
url = 'https://www.bbc.com/news'

# Step 1: Fetch HTML
response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')

    # Step 2: Find headline elements (adjust the selector as per site structure)
    headlines = soup.find_all('h3')

    news_data = []
    for headline in headlines:
        title = headline.get_text().strip()
        # Attempt to find link
        a_tag = headline.find_parent('a')
        link = 'https://www.bbc.com' + a_tag['href'] if a_tag and 'href' in a_tag.attrs else ''

        if title and link:
            news_data.append({'Title': title, 'Link': link})

    # Step 3: Save to CSV
    df = pd.DataFrame(news_data)
    df.to_csv('bbc_headlines.csv', index=False)
    print("✅ Scraping completed! Data saved to bbc_headlines.csv")
else:
    print(f"❌ Failed to fetch page: {response.status_code}")
