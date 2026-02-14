import requests
from bs4 import BeautifulSoup

# Step 1: Request halaman website
url = "https://quotes.toscrape.com/"
response = requests.get(url)

# Step 2: Parse HTML
soup = BeautifulSoup(response.content, 'html.parser')

# Step 3: Extract data
quotes = soup.find_all('span', class_='text')
authors = soup.find_all('small', class_='author')

# Step 4: Tampilkan hasil
print("=== QUOTES DAN AUTHOR YANG BERHASIL DI-SCRAPE ===\n")
for i in range(len(quotes)):
    print(f"{i+1}. {quotes[i].text}")
    print(f"   - Oleh: {authors[i].text}\n")