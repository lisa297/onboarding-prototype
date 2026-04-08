# Project Title
Onboarding prototype

## Description
This project automates the process of Onboarding for a new client using AI. It aotumates 
searchesing the internet for data about the client, extracts the relevent 
data and generates a personalized script for the client.

## Features
- Search for a business online using Google Search API.
- Scrape the first few websites for relevant business information.
- Use OpenAI to extract structured data from raw text.
- Normalize the data to a standard format.
- Generate a professional Onboarding script in Hebrew.

## Prerequisites
- Python 3.10+
- OpenAI API key
- SerpAPI key

## Setup
- Set your API keys in ai_extract.py and onboarding.py:
- SERP_API_KEY = "YOUR_SERP_API_KEY"
- OPENAI_API_KEY = "YOUR_OPENAI_API_KEY"

## Installation
- pip install -r requirements.txt
- Run the script:
- python main.py

## How It Works
- Search & Scrape:
ai_extract.py uses SerpAPI to find the business online and scrape content from the top results.
- Extract & Standardize:
GPT extracts key information (description, hours, services, reviews) from scraped text.
data_mapper.py normalizes it into a consistent format.
- Generate Script:
onboarding.py uses GPT-5 to create a natural, professional onboarding conversation in Hebrew, using the collected data.



