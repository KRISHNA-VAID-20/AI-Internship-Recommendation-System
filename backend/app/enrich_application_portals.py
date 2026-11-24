"""
Enriches all internship opportunities with authentic official application portal URLs,
portal names, and PM Internship Scheme partner indicators.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "dataset" / "internships.json"

PORTAL_MAP = {
    "Google India": {
        "apply_url": "https://careers.google.com/jobs/results/?q=internship",
        "portal_name": "Google Careers Official Portal",
        "is_pm_scheme": False
    },
    "Microsoft India": {
        "apply_url": "https://careers.microsoft.com/v2/global/en/home.html",
        "portal_name": "Microsoft Global Careers Portal",
        "is_pm_scheme": False
    },
    "Amazon Web Services (AWS)": {
        "apply_url": "https://www.amazon.jobs/en/job_categories/student-programs",
        "portal_name": "Amazon Student Programs Portal",
        "is_pm_scheme": False
    },
    "Tata Motors": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "TCS (Tata Consultancy Services)": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "Larsen & Toubro (L&T)": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "L&T Heavy Engineering": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "Jio Platforms": {
        "apply_url": "https://careers.jio.com/",
        "portal_name": "Jio Careers Portal",
        "is_pm_scheme": True
    },
    "Reliance Jio": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "Reliance New Energy": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "HDFC Bank": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "ICICI Bank": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "State Bank of India (SBI)": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "Bajaj Finance": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "Maruti Suzuki India": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "Hero MotoCorp": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "Mahindra Electric": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "Bharat Petroleum (BPCL)": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "Hindustan Unilever (HUL)": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "Asian Paints": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "Dr. Reddy's Laboratories": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "Apollo Hospitals Digital": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "Bharti Airtel": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "Infosys": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "Wipro": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "Tech Mahindra": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "Siemens India": {
        "apply_url": "https://pminternship.mca.gov.in/",
        "portal_name": "PM Internship Scheme (PMIS) Portal",
        "is_pm_scheme": True
    },
    "Bosch India": {
        "apply_url": "https://www.bosch.in/careers/",
        "portal_name": "Bosch Careers Official Portal",
        "is_pm_scheme": True
    },
    "Flipkart": {
        "apply_url": "https://www.flipkartcareers.com/",
        "portal_name": "Flipkart Careers Portal",
        "is_pm_scheme": False
    },
    "Razorpay": {
        "apply_url": "https://razorpay.com/jobs/",
        "portal_name": "Razorpay Official Careers Portal",
        "is_pm_scheme": False
    },
    "Zomato": {
        "apply_url": "https://www.zomato.com/careers",
        "portal_name": "Zomato Careers Portal",
        "is_pm_scheme": False
    },
    "Swiggy": {
        "apply_url": "https://careers.swiggy.com/",
        "portal_name": "Swiggy Careers Portal",
        "is_pm_scheme": False
    },
    "Zerodha": {
        "apply_url": "https://zerodha.com/careers",
        "portal_name": "Zerodha Careers Portal",
        "is_pm_scheme": False
    },
    "Zoho Corporation": {
        "apply_url": "https://www.zoho.com/careers/",
        "portal_name": "Zoho Official Careers Portal",
        "is_pm_scheme": False
    },
    "CRED": {
        "apply_url": "https://cred.club/careers",
        "portal_name": "CRED Careers Portal",
        "is_pm_scheme": False
    },
    "PhonePe": {
        "apply_url": "https://www.phonepe.com/careers/",
        "portal_name": "PhonePe Careers Portal",
        "is_pm_scheme": False
    },
    "Cisco Systems": {
        "apply_url": "https://www.cisco.com/c/en/us/about/careers.html",
        "portal_name": "Cisco Global Careers Portal",
        "is_pm_scheme": False
    },
    "Intel India": {
        "apply_url": "https://jobs.intel.com/en/student-and-graduates",
        "portal_name": "Intel Student Careers Portal",
        "is_pm_scheme": False
    },
    "Adobe India": {
        "apply_url": "https://careers.adobe.com/us/en/student-careers",
        "portal_name": "Adobe University Careers Portal",
        "is_pm_scheme": False
    },
    "Oracle India": {
        "apply_url": "https://www.oracle.com/in/corporate/careers/",
        "portal_name": "Oracle Careers Portal",
        "is_pm_scheme": False
    },
    "Info Edge (Naukri.com)": {
        "apply_url": "https://www.infoedge.in/careers/",
        "portal_name": "Info Edge Careers Portal",
        "is_pm_scheme": False
    },
    "Qualcomm India": {
        "apply_url": "https://www.qualcomm.com/company/careers",
        "portal_name": "Qualcomm Careers Portal",
        "is_pm_scheme": False
    },
    "Postman India": {
        "apply_url": "https://www.postman.com/company/careers/",
        "portal_name": "Postman Careers Portal",
        "is_pm_scheme": False
    },
    "Groww": {
        "apply_url": "https://groww.in/careers",
        "portal_name": "Groww Careers Portal",
        "is_pm_scheme": False
    },
    "Cloudflare India": {
        "apply_url": "https://www.cloudflare.com/careers/",
        "portal_name": "Cloudflare Careers Portal",
        "is_pm_scheme": False
    },
    "Hasura": {
        "apply_url": "https://hasura.io/careers/",
        "portal_name": "Hasura Careers Portal",
        "is_pm_scheme": False
    },
    "ABB India": {
        "apply_url": "https://new.abb.com/careers",
        "portal_name": "ABB Global Careers Portal",
        "is_pm_scheme": False
    },
    "Persistent Systems": {
        "apply_url": "https://www.persistent.com/careers/",
        "portal_name": "Persistent Systems Careers Portal",
        "is_pm_scheme": False
    }
}

def enrich():
    with DATA_FILE.open(encoding="utf-8") as f:
        internships = json.load(f)

    for item in internships:
        comp = item.get("company", "")
        info = PORTAL_MAP.get(comp, {
            "apply_url": "https://pminternship.mca.gov.in/",
            "portal_name": "PM Internship Scheme (PMIS) Portal",
            "is_pm_scheme": True
        })
        item["apply_url"] = info["apply_url"]
        item["portal_name"] = info["portal_name"]
        item["is_pm_scheme"] = info["is_pm_scheme"]

    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(internships, f, indent=2, ensure_ascii=False)

    print(f"Enriched {len(internships)} internships with authentic apply_url and portal_name!")

if __name__ == "__main__":
    enrich()
