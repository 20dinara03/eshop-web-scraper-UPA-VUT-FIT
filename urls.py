# Import required libraries
import requests
from bs4 import BeautifulSoup
import time
import random

# Base URL for the product category
base_url = "https://www.chainreactioncycles.com/bikes/mountain-bikes"
product_urls = []
page_number = 1  # Start from the first page

# Create a session object
session = requests.Session()

# A more extensive list of User-Agent strings
user_agents_list = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/93.0.4577.63 Safari/537.36',
    'Mozilla/5.0 (X11; Linux x86_64; rv:107.0) Gecko/20100101 Firefox/107.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/107.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36',
]

# Function to retrieve product links from the current page
def get_product_links(page_url):
    # Randomly select a User-Agent from the list
    headers = {
        "User-Agent": random.choice(user_agents_list),
        "Referer": base_url,
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
        "DNT": "1" 
    }
    
    # Perform GET request
    response = session.get(page_url, headers=headers)
    
    # Check the response status
    if response.status_code == 403:
        print("Access Forbidden (403). Trying a different User-Agent...")
        return []
    elif response.status_code != 200:
        print(f"Error while requesting page: {response.status_code}")
        return []
    
    # Parse the page using BeautifulSoup
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Find all elements with product links
    products = soup.find_all('a', class_='ProductImageList')
    
    # Extract product URLs
    return [product['href'] for product in products if 'href' in product.attrs]

# Main loop for collecting links
while len(product_urls) < 150:
    print(f"Fetching page {page_number}...")
    
    # Construct the URL for the current page with pagination
    page_url = f"{base_url}?dcp={page_number}&dppp=60&OrderBy=rank"
    
    # Retrieve product links from the current page
    links = get_product_links(page_url)
    
    # Check for the presence of product links
    if not links:
        print(f"No products found on page {page_number}.")
        break
    
    product_urls.extend(links)
    
    # Delay between requests to avoid being blocked
    time.sleep(random.uniform(2, 5))  
    
    # Move to the next page
    page_number += 1

# Remove duplicates and limit to 150 links
product_urls = list(set(product_urls))[:150]

# Output collected links to a file
with open('urls.txt', 'w', encoding='utf-8') as f:
    for url in product_urls:
        f.write(f"https://www.chainreactioncycles.com{url}\n")  # Full URLs
