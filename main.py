import db
import linkedin
import apollo
import gmail

DEVELOPER_EMAIL_TEMPLATE = """
Subject: Interested in opportunities at {company_name}

Hi {developer_name},

I saw that {company_name} is hiring for junior software developers. I'm a software developer with experience in [Your Skills], and I'm very interested in learning more about your team.

Would you be open to a brief chat sometime next week?

Best,
[Your Name]
"""

HIRING_MANAGER_EMAIL_TEMPLATE = """
Subject: Application for Junior Software Developer

Hi {manager_name},

I'm writing to express my interest in the Junior Software Developer position at {company_name} that I saw on LinkedIn.

I have [X] years of experience in [Your Skills] and I'm confident I have the skills to succeed in this role. My resume is attached for your review.

Thank you for your time and consideration.

Best,
[Your Name]
"""

def main():
    db.init_db()
    
    print("Searching for jobs on LinkedIn...")
    companies = linkedin.search_linkedin_jobs()
    
    for company in companies:
        company_name = company["name"]
        print(f"Found company: {company_name}")
        
        # Find company domain (you may need a more robust way to do this)
        company_domain = apollo.find_company_domain(company_name)
        if not company_domain:
            print(f"Could not find domain for {company_name}. Skipping.")
            continue

        print(f"Finding contacts at {company_name}...")
        contacts = apollo.find_contacts(company_domain)
        
        for contact in contacts:
            if not db.is_contacted(contact["email"]):
                print(f"Sending email to {contact['name']}")
                email_body = DEVELOPER_EMAIL_TEMPLATE.format(
                    company_name=company_name,
                    developer_name=contact["name"].split()[0]
                )
                gmail.send_email(contact["email"], f"Interest in {company_name}", email_body)
                db.add_contact(contact["name"], contact["email"], "developer", company_name)

        # You would also have logic here to find and email hiring managers

if __name__ == "__main__":
    main()
