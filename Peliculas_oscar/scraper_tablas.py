import pandas as pd
import requests

url = "https://en.wikipedia.org/wiki/List_of_Academy_Award%E2%80%93nominated_films#Multiple_Year_Nominees"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}
html = requests.get(url, headers=headers).text
tables = pd.read_html(html)

print("Tablas encontradas:", len(tables))
print(tables[0].head())
