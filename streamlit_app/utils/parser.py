
import requests
from bs4 import BeautifulSoup
import re

def extract_text_from_url(url):
    headers = {'User-Agent': 'Mozilla/5.0'}
    r = requests.get(url, headers=headers, timeout=10)
    soup = BeautifulSoup(r.text, 'html.parser')
    title = soup.title.string if soup.title else ''
    text_parts = soup.find_all(['p', 'article', 'main'])
    text = ' '.join([p.get_text(separator=' ') for p in text_parts])
    clean_text = re.sub(r'\s+', ' ', text).strip()
    return title, clean_text