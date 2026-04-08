from serpapi import GoogleSearch
import requests
from bs4 import BeautifulSoup
from openai import OpenAI
import json

SERP_API_KEY = "YOUR_SERP_API_KEY"
OPENAI_API_KEY = "YOUR_OPENAI_API_KEY"

client = OpenAI(api_key=OPENAI_API_KEY)

# ===============
# Fetch websites
# ===============
def get_business_sites(business_name):
    params = {
        "engine": "google",
        "q": business_name,
        "hl": "he",
        "gl": "il",
        "api_key": SERP_API_KEY
    }
    search = GoogleSearch(params)
    results = search.get_dict()

    links = []
    for res in results.get("organic_results", [])[:5]:
        if "link" in res:
            links.append(res["link"])
    return links

def scrape_site(url):
    try:
        response = requests.get(url, timeout=5)
        soup = BeautifulSoup(response.text, "html.parser")
        texts = [tag.get_text() for tag in soup.find_all(["p", "h1", "h2", "span"])]
        return " ".join(texts)[:3000]
    except:
        return ""

# ==========================
# Send text to AI and extract JSON
# ==========================
def extract_business_data(business_name, text):
    prompt = f"""You have information about a business named {business_name}:  
{text}  
Extract JSON with: 
- description (business description) 
- hours (working hours if available) 
- reviews (3 possible reviews) 
- services (main services) 
- name (business name)"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return json.loads(response.choices[0].message.content)

def build_business_catalog(business_name):
    sites = get_business_sites(business_name)
    all_text = ""
    for site in sites:
        content = scrape_site(site)
        all_text += content + "\n"
    catalog = extract_business_data(business_name, all_text)
    return catalog