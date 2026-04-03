import os
import requests
from dotenv import load_dotenv

load_dotenv()

RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY")
RAPIDAPI_HOST = "linkedin-jobs-scraper-api.p.rapidapi.com"

def search_linkedin_jobs():
    url = f"https://{RAPIDAPI_HOST}/jobs"
    headers = {
        "X-RapidAPI-Key": RAPIDAPI_KEY,
        "X-RapidAPI-Host": RAPIDAPI_HOST
    }
    querystring = {
        "keywords": "L1 software developer, junior software developer",
        "location": "United States",
        "posted_time": "1d", # Last 24 hours
        "job_type": "F", # Full-time
    }

    try:
        response = requests.get(url, headers=headers, params=querystring)
        response.raise_for_status() # Raise an exception for bad status codes
        jobs = response.json()
        
        companies = []
        for job in jobs:
            company_name = job.get("company_name")
            company_domain = None # The API doesn't directly provide a domain
            hiring_manager = None # The API doesn't reliably provide this

            if company_name:
                companies.append({
                    "name": company_name,
                    "domain": company_domain, # Will need to be found another way
                    "hiring_manager": hiring_manager
                })
        return companies

    except requests.exceptions.RequestException as e:
        print(f"Error querying LinkedIn API: {e}")
        return []
