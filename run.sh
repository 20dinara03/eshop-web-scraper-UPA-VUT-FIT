#!/bin/bash

# Running the script to get the product URL list
python3 urls.py

# Saving the URLs to the file url_test.txt
cp urls.txt url_test.txt

# Checking if there are at least 10 URLs in the file
if [[ $(wc -l < url_test.txt) -lt 10 ]]; then
    echo "Not enough URLs in url_test.txt (at least 10 required)."
    exit 1
fi

# Getting the first 10 URLs and processing them
while IFS= read -r url; do
    product_info=$(python3 data.py --urls "$url") # Passing URL as an argument
    echo "$product_info"
    echo
done < <(head -n 10 url_test.txt)

