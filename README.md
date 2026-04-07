Local Business Onboarding Script Generator

This project automates the process of generating Onboarding scripts for local businesses in Israel. It uses web scraping, Google search, and OpenAI’s GPT models to gather business information and create a natural sales conversation script.

Features
Search for a business online using Google Search API.
Scrape the first few websites for relevant business information.
Use OpenAI to extract structured data from raw text.
Normalize the data to a standard format.
Generate a professional Onboarding script in Hebrew for sales calls.
Modular design with separate files for extraction, mapping, and script generation.
File Structure
.
├── ai_extract.py      # Fetches sites, scrapes text, extracts business data using AI
├── data_mapper.py     # Converts raw JSON into a standard format
├── onboarding.py      # Generates Onboarding scripts from standardized data
├── main.py            # Orchestrates the flow end-to-end
├── README.md
Requirements
Python 3.10+
OpenAI API key
SerpAPI key

Python packages required:

pip install openai serpapi requests beautifulsoup4
Setup
Set your API keys in ai_extract.py and onboarding.py:
SERP_API_KEY = "YOUR_SERP_API_KEY"
OPENAI_API_KEY = "YOUR_OPENAI_API_KEY"
Install dependencies:
pip install -r requirements.txt
Run the script:
python main.py
How It Works
Search & Scrape:
ai_extract.py uses SerpAPI to find the business online and scrape content from the top results.
Extract & Standardize:
GPT extracts key information (description, hours, services, reviews) from scraped text.
data_mapper.py normalizes it into a consistent format.
Generate Script:
onboarding.py uses GPT-5 to create a natural, professional onboarding conversation in Hebrew, using the collected data.
Notes
The script currently limits scraped text to 3000 characters per site to avoid API overload.
The onboarding script is designed to be under 2 minutes.
All outputs are in Hebrew to match the target audience.
Future Improvements
Add caching to reduce repeated API calls.
Include social media and contact info in the standardized data.
Support multiple languages.
Integrate with a web dashboard for batch processing multiple businesses.
