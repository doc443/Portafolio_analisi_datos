import requests
from bs4 import BeautifulSoup
from pathlib import Path

url = "https://en.wikipedia.org/wiki/List_of_Academy_Award%E2%80%93nominated_films#Multiple_Year_Nominees"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

# Busca los párrafos dentro del contenido principal del artículo
contenido = soup.find("div", class_="mw-parser-output")
paragraphs = [p.get_text(strip=True) for p in contenido.find_all("p") if p.get_text(strip=True)]

if paragraphs:
    print("Primer párrafo:", paragraphs[0])
else:
    print("No se encontraron párrafos. Revisa el código de estado:", response.status_code)
