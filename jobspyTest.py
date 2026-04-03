from jobspy import scrape_jobs
import pandas as pd
print("Testing JobSpy to scrape LinkedIn jobs...")

# Configure pandas to display full output in the terminal
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200) # Adjust width for your terminal
pd.set_option('display.max_colwidth', 80) # Adjust column width

try:
    # Scrape for junior software developer jobs posted in the last 24 hours
    jobs_df = scrape_jobs(
        site_name=["linkedin"],
        search_term="junior software developer",
        location="United States",
        results_wanted=15,
        hours_old=24
    )

    if jobs_df is not None and not jobs_df.empty:
        print(f"\nSuccessfully found {len(jobs_df)} jobs on LinkedIn.")
        print("Here are the first few results:")
        # Print the DataFrame, which provides a nice tabular format
        print(jobs_df.head())

        # To see all results, you can save them to a CSV file
        # jobs_df.to_csv("jobspy_linkedin_results.csv", index=False)
        # print("\nFull results have been saved to jobspy_linkedin_results.csv")

    else:
        print("\nNo jobs found. This could be due to LinkedIn's rate-limiting, a lack of matching jobs, or a failed scrape.")

except Exception as e:
    print(f"\nAn error occurred during the scrape: {e}")
    print("This is common and often indicates that LinkedIn has temporarily blocked the request. You can try again later or look into using proxies as recommended by the JobSpy documentation.")
