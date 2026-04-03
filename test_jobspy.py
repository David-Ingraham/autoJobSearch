from jobspy import scrape_jobs
import pandas as pd

print("Starting targeted company search on LinkedIn...")

# Configure pandas for better terminal output
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 220)
pd.set_option('display.max_colwidth', 80)

search_queries = [
    {'search_term': 'software developer internship', 'location': 'New York, NY', 'is_remote': False},
    {'search_term': 'software developer internship', 'is_remote': True},
    {'search_term': 'entry level software developer, associate software developer, mid level software developer', 'location': 'New York, NY', 'is_remote': False},
    {'search_term': 'entry level software developer, associate software developer, mid level software developer', 'is_remote': True},
]

all_jobs_list = []

for i, query in enumerate(search_queries):
    print(f"\n--- Running search {i+1}/{len(search_queries)}: term='{query['search_term']}', location='{query.get('location', 'Remote')}' ---")
    try:
        jobs_df = scrape_jobs(
            site_name=["linkedin"],
            search_term=query['search_term'],
            location=query.get('location'),
            is_remote=query.get('is_remote', False),
            results_wanted=25, # Increased to get more companies
            hours_old=48, # Broadened to 2 days
            linkedin_fetch_description=False # Faster since we only need company name for now
        )
        if jobs_df is not None and not jobs_df.empty:
            print(f"Found {len(jobs_df)} jobs.")
            all_jobs_list.append(jobs_df)
        else:
            print("No jobs found for this query.")
    except Exception as e:
        print(f"An error occurred during this search: {e}")

if all_jobs_list:
    combined_jobs_df = pd.concat(all_jobs_list, ignore_index=True)
    print(f"\nFound a total of {len(combined_jobs_df)} jobs across all searches (before deduplication).")

    # Create a clean, deduplicated list of companies
    # We use 'company_url' as the most reliable unique identifier
    unique_companies_df = combined_jobs_df[['company', 'company_url']].copy()
    unique_companies_df.dropna(subset=['company_url'], inplace=True)
    unique_companies_df.drop_duplicates(subset=['company_url'], keep='first', inplace=True)

    print(f"\nSuccessfully identified {len(unique_companies_df)} unique companies hiring for these roles.")
    print("Here is a sample of the companies found:")
    print(unique_companies_df.head())

    # Save the unique companies to a new CSV file
    unique_companies_df.to_csv("companies_to_contact.csv", index=False)
    print("\n✅ A clean list of unique companies has been saved to companies_to_contact.csv")
else:
    print("\nNo companies were found across any of the searches.")
