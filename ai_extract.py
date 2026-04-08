from serpapi import GoogleSearch
import requests
from bs4 import BeautifulSoup
from openai import OpenAI
import json

SERP_API_KEY = "YOUR_SERP_API_KEY"
OPENAI_API_KEY = "YOUR_OPENAI_API_KEY"

client = OpenAI(api_key=OPENAI_API_KEY)

# ==========================
# שליפת אתרים וטקסטים
# ==========================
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
# שליחת טקסט ל-AI והפקת JSON
# ==========================
def extract_business_data(business_name, text):
    prompt = f"""יש לך מידע על עסק בשם {business_name}:  
{text}  
תוציא JSON עם: 
- description (תיאור העסק) 
- hours (שעות פעילות אם יש) 
- reviews (3 חוות דעת אפשריות) 
- services (שירותים עיקריים) 
- name (שם העסק)"""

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