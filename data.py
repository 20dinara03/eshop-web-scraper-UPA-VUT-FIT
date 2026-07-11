import requests
from bs4 import BeautifulSoup
import csv
import time
import argparse

# Function to extract product details
def extract_product_data(url):
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/103.0.0.0 Safari/537.36'
        }
        response = requests.get(url, headers=headers)
        if response.status_code != 200:
            print(f"Failed to retrieve {url} with status code {response.status_code}")
            return None

        soup = BeautifulSoup(response.content, 'html.parser')

        # Initialize an empty dictionary to store extracted data
        product_data = {}

        # Extract product name
        try:
            product_name = soup.find('li', class_='last').text.strip()
            product_data['product_name'] = product_name
        except AttributeError:
            product_data['product_name'] = 'N/A'
            print(f"Product Name not found for URL: {url}")

        # Extract price
        try:
            price = soup.find('span', id='lblSellingPrice').text.strip()
            product_data['price'] = price
        except AttributeError:
            product_data['price'] = 'N/A'
            print(f"Price not found for URL: {url}")

        # Extract color
        try:
            color = soup.find('span', id='colourName').text.strip()
            product_data['colour'] = color
        except AttributeError:
            product_data['colour'] = 'N/A'
            print(f"Color not found for URL: {url}")

        # Extract available sizes
        available_sizes = []
        sizes_list = soup.find('ul', id='ulSizes')
        if sizes_list:
            for size_item in sizes_list.find_all('li'):
                size_name = size_item.get('data-text', 'N/A')
                stock_qty = int(size_item.get('data-stock-qty', 0))
                if stock_qty > 0:  # Only include sizes with stock
                    available_sizes.append(size_name)

        product_data['available_sizes'] = ', '.join(available_sizes) if available_sizes else 'N/A'

        # Extract product description
        try:
            description = soup.find('div', itemprop='description').get_text(strip=True, separator=' ')
            product_data['description'] = description
        except AttributeError:
            product_data['description'] = 'N/A'
            print(f"Description not found for URL: {url}")

        return product_data

    except Exception as e:
        print(f"An error occurred while processing {url}: {e}")
        return None

# Function to load URLs from a file
def load_urls(file_path):
    with open(file_path, 'r') as file:
        urls = [line.strip() for line in file]
    return urls

# Function to save data in TSV format
def save_to_tsv(data, file_path):
    with open(file_path, 'w', newline='') as tsvfile:
        writer = csv.writer(tsvfile, delimiter='\t')
        # Write header row
        writer.writerow(['Product Name', 'Price', 'Colour', 'Available Sizes', 'Description'])
        # Write data row by row
        for product in data:
            writer.writerow([
                product.get('product_name', 'N/A'),
                product.get('price', 'N/A'),
                product.get('colour', 'N/A'),
                product.get('available_sizes', 'N/A'),
                product.get('description', 'N/A')
            ])

# Main function
def main():
    # Argument parser to handle optional URL input
    parser = argparse.ArgumentParser(description='Extract product data from URLs.')
    parser.add_argument('--urls', nargs='*', help='List of URLs to process')
    args = parser.parse_args()

    # Step 1: Load URLs from file or arguments
    if args.urls:
        urls = args.urls  # URLs passed via command line
    else:
        urls = load_urls('urls.txt')  # Default to loading from file

    total_urls = len(urls)  # Total number of URLs

    # Step 2: Extract data for each URL
    all_product_data = []
    for index, url in enumerate(urls, start=1):
        print(f"Processing {index}/{total_urls}")  # Print current progress
        product_data = extract_product_data(url)
        if product_data:  # Only append if product_data is not None
            all_product_data.append(product_data)

        time.sleep(2)  # Adding delay of 2 seconds between requests

    # Step 3: Output the extracted data
    if args.urls:
        # Print to stdout if URLs were provided as arguments
        for product in all_product_data:
            print(f"Product Name: {product.get('product_name', 'N/A')}")
            print(f"Price: {product.get('price', 'N/A')}")
            print(f"Colour: {product.get('colour', 'N/A')}")
            print(f"Available Sizes: {product.get('available_sizes', 'N/A')}")
            print(f"Description: {product.get('description', 'N/A')}")
            print()  # Print a new line for better readability
    else:
        # Save to TSV file if URLs were loaded from file
        save_to_tsv(all_product_data, 'data.tsv')

if __name__ == '__main__':
    main()
