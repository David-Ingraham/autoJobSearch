import os
import requests
from dotenv import load_dotenv

load_dotenv()

APOLLO_API_KEY = os.getenv("APOLLO_API_KEY")

def find_company_domain(company_name):
    # This is a placeholder. A real implementation would need a way to
    # reliably find a company's domain from its name. This could be a 
    # separate API call (e.g., to a service like Clearbit) or a web search.
    # For this example, we'll simulate it.
    return f"{company_name.lower().replace(' ', '')}.com"

def find_contacts(company_domain):
    if not APOLLO_API_KEY:
        print("Apollo API key not found.")
        return []

    url = "https://api.apollo.io/v1/mixed_people/search"
    headers = {
        "Content-Type": "application/json",
        "Cache-Control": "no-cache"
    }
    data = {
        "api_key": APOLLO_API_KEY,
        "q_organization_domains": company_domain,
        "person_titles": ["Software Engineer", "Developer"],
        "page": 1,
        "per_page": 10
    }

    try:
        response = requests.post(url, json=data, headers=headers)
        response.raise_for_status()
        results = response.json()
        
        contacts = []
        for person in results.get("people", []):
            if person.get("email") and not person.get("title", "").lower().startswith("manager"):
                contacts.append({
                    "name": person.get("name"),
                    "email": person.get("email")
                })
        return contacts

    except requests.exceptions.RequestException as e:
        print(f"Error querying Apollo API for {company_domain}: {e}")
        return []
