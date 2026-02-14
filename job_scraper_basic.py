import requests
from bs4 import BeautifulSoup
import time

def scrape_jobs():
    """
    Scraper sederhana untuk mengambil data lowongan kerja
    """
    
    # URL contoh - kita pakai website demo dulu
    url = "https://realpython.github.io/fake-jobs/"
    
    print("🔍 Mulai scraping job listings...")
    print(f"📍 URL: {url}\n")
    
    # Step 1: Request halaman
    try:
        response = requests.get(url)
        response.raise_for_status()  # Check jika ada error
    except requests.exceptions.RequestException as e:
        print(f"❌ Error saat request: {e}")
        return
    
    # Step 2: Parse HTML
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Step 3: Find semua job cards
    job_cards = soup.find_all('div', class_='card-content')
    
    print(f"✅ Berhasil menemukan {len(job_cards)} lowongan kerja!\n")
    print("=" * 70)
    
    # Step 4: Extract data dari setiap job
    jobs_data = []
    
    for i, job in enumerate(job_cards, 1):
        # Extract job title
        title_element = job.find('h2', class_='title')
        title = title_element.text.strip() if title_element else "N/A"
        
        # Extract company name
        company_element = job.find('h3', class_='company')
        company = company_element.text.strip() if company_element else "N/A"
        
        # Extract location
        location_element = job.find('p', class_='location')
        location = location_element.text.strip() if location_element else "N/A"
        
        # Extract description (preview)
        desc_element = job.find('p', class_='')
        description = desc_element.text.strip()[:100] + "..." if desc_element else "N/A"
        
        # Simpan ke list
        job_info = {
            'title': title,
            'company': company,
            'location': location,
            'description': description
        }
        jobs_data.append(job_info)
        
        # Tampilkan ke terminal
        print(f"\n📌 Job #{i}")
        print(f"Position  : {title}")
        print(f"Company   : {company}")
        print(f"Location  : {location}")
        print(f"Preview   : {description}")
        print("-" * 70)
        
        # Delay kecil untuk etika scraping
        time.sleep(0.1)
    
    print(f"\n✅ Selesai! Total {len(jobs_data)} lowongan berhasil di-scrape")
    
    return jobs_data

# Main program
if __name__ == "__main__":
    jobs = scrape_jobs()