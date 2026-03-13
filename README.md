# Sreality Flats Scraper

A simple Python script to scrape apartment rental listings in Prague directly from the **Sreality.cz** hidden API, helping to find the best deals based on the price per square meter.

## What it does
* Bypasses the website's frontend and fetches real estate data directly via their JSON API.
* Uses **Pandas** and **Regex** to clean raw text (e.g., extracting exact square meters from strings like "Pronájem bytu 2+kk 54 m²").
* Calculates the exact `price_per_sqm` for each flat to find true value.
* Generates direct, clickable URLs for each property.
* Sorts and saves the best results into a clean CSV file.

## Tools Used
* Python 3
* `pandas` (Data cleaning, Regex extraction & math)
* `requests` (API calls)

## Output
The script generates a `prague_flats.csv` file containing the district, total price, area, calculated price per square meter, and a direct link to the listing.