import pandas as pd
import requests

url = "https://www.sreality.cz/api/cs/v2/estates?category_main_cb=1&category_type_cb=2&locality_region_id=10&per_page=60"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

###pandas settings
pd.set_option('display.max_columns', None) #display all columns
pd.set_option('display.width', 9999) #prevent wrapping out of the output

response = requests.get(url, headers=headers)
data = response.json()

raw_flats = []

for item in data.get("_embedded", {}).get("estates", []):
    name = item.get('name', '')
    price = item.get('price', '')
    locality = item.get('locality', '')

    hash_id = item.get('hash_id', '')
    cat_sub = item.get('category_sub_cb', '1+1')
    seo_locality = item.get('seo', {}).get('locality', 'praha')
    link = f"https://www.sreality.cz/detail/pronajem/byt/{cat_sub}/{seo_locality}/{hash_id}" if hash_id else 'no link'

    raw_flats.append({
        "name": name,
        "locality": locality,
        "price": price,
        "link": link
    })

df = pd.DataFrame(raw_flats)

df['area'] = df['name'].str.extract(r'(\d+)\s*m').astype(int)
df = df.dropna(subset = ['area'])
df = df[df['price'] > 1]

df['price per sqm'] = (df['price'] / df['area']).astype(int)

#sort by price per square meter
df = df.sort_values(by = 'price per sqm')
df = df[['locality', 'price', 'area', 'price per sqm', 'link']]

print("Total flats number: ", len(df))
print(df.head(25))

df.to_csv('prague_flats.csv', index=False, encoding = 'utf-8')