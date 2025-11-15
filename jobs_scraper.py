import requests
from bs4 import BeautifulSoup
import csv

URL = "https://business.livermorechamber.org/jobs/"
headers = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X)"}

response = requests.get(URL, headers=headers)
soup = BeautifulSoup(response.text, "lxml")

jobs = []

for posted in soup.find_all(string=lambda t: t.strip().startswith("Posted ")):
    posted_date = posted.strip().replace("Posted ", "")
    container = posted.parent

    # Job title
    title_tag = container.find_next(["h3", "h4", "h5"])
    if not title_tag:
        continue
    
    job_link_tag = title_tag.find("a")
    if job_link_tag:
        job_title = job_link_tag.get_text(strip=True)
        job_url = job_link_tag.get("href")
    else:
        job_title = title_tag.get_text(strip=True)
        job_url = URL

    # Company name
    company_tag = title_tag.find_next("a")
    company_name = company_tag.get_text(strip=True) if company_tag else ""

    # Category
    category_line = title_tag.find_next(string=lambda t: "Categories:" in t)
    category = category_line.replace("Categories:", "").strip() if category_line else ""

    jobs.append({
        "Company Name": company_name,
        "Job Title": job_title,
        "Category": category,
        "Location": "Livermore, CA",
        "Job URL": job_url,
        "Contact Email": "",
        "Contact Phone": "",
        "Posted Date": posted_date,
        "Summary": "",
        "Source URL": URL
    })

# Write CSV file
with open("livermore_jobs_scraped.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "Company Name", "Job Title", "Category", "Location", "Job URL",
        "Contact Email", "Contact Phone", "Posted Date", "Summary", "Source URL"
    ])
    writer.writeheader()
    writer.writerows(jobs)

print(f"Scraped {len(jobs)} jobs successfully.")
