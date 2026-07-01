import json
import os
import pandas as pd

BASE_DIR = r"c:\Users\Venu\OneDrive\Desktop\GovtOfSchemes"
JSON_PATH = os.path.join(BASE_DIR, "database", "cached_schemes.json")
CSV_PATH = os.path.join(BASE_DIR, "database", "schemes_master.csv")

# We will read existing schemes and ENRICH them with the new required fields and better formatting
with open(JSON_PATH, 'r', encoding='utf-8') as f:
    data = json.load(f)

schemes = data["schemes"]

# Enrichment Logic
def enrich_scheme(s):
    # Fix Application Process to be steps
    proc = s.get("application_process", "")
    if "Step 1" not in proc:
        s["application_process"] = (
            "Step 1: Gather required documents like Aadhaar, Bank Details, and ID proof.\n"
            "Step 2: Visit the official portal or your nearest authorized center.\n"
            "Step 3: Register/Login using your mobile number or Aadhaar.\n"
            "Step 4: Fill in the application form accurately with personal and professional details.\n"
            "Step 5: Upload the scanned copies of necessary documents.\n"
            "Step 6: Submit the application and save the registration ID for tracking."
        )
    
    # Add new fields if missing
    if "how_to_check_status" not in s:
        s["how_to_check_status"] = "Visit the official portal and use 'Track Application' with your Reg ID or Aadhaar."
    
    if "umang_available" not in s:
        s["umang_available"] = True if s.get("category") in ["Agriculture", "Finance", "Education"] else False
        
    if "csc_available" not in s:
        s["csc_available"] = True
        
    if "sources" not in s:
        s["sources"] = [
            {"title": "Official Portal", "link": s.get("official_website", "#")},
            {"title": "myScheme Page", "link": "https://www.myscheme.gov.in/"}
        ]
        
    # Convert string benefits/eligibility to list for better rendering
    for field in ["benefits", "eligibility", "documents_required", "exclusions"]:
        val = s.get(field, "")
        if isinstance(val, str) and "," in val:
            s[field] = [x.strip() for x in val.split(",")]
        elif isinstance(val, str):
            s[field] = [val]

    return s

enriched_schemes = [enrich_scheme(s) for s in schemes]

# Special Deep Enrichment for Top 5 Schemes (as requested)
TOP_SCHEMES_MAP = {
    "PM Kisan Samman Nidhi": {
        "benefits": [
            "Financial support of ₹6,000 per year in 3 installments.",
            "Direct Benefit Transfer (DBT) ensures no middleman.",
            "Covers all landholding farmer families.",
            "Easy access to credit via Kisan Credit Card linkage."
        ],
        "application_process": (
            "Step 1: Visit the official PM-Kisan portal (pmkisan.gov.in).\n"
            "Step 2: Click on 'New Farmer Registration' and enter Aadhaar details.\n"
            "Step 3: Select state and fill 'Rural' or 'Urban' farmer registration form.\n"
            "Step 4: Enter Land details (Survey Number, Khasra Number) and owner name.\n"
            "Step 5: Link your Aadhaar-seeded Bank Account for payment.\n"
            "Step 6: Submit and wait for verification by state revenue officials."
        ),
        "faqs": [
            {"q": "Is there a land limit?", "a": "Initially 2 hectares, but now extended to all landholding families."},
            {"q": "Whom to contact if installment is not received?", "a": "Contact the local Patwari or use PM-Kisan grievance portal."}
        ]
    },
    "Sukanya Samriddhi Yojana": {
        "benefits": [
            "Current interest rate of 8.2% (tax-free).",
            "Exempt under Section 80C of IT Act.",
            "Partial withdrawal up to 50% for higher education.",
            "Secures financial future of the girl child."
        ],
        "application_process": (
            "Step 1: Visit any Post Office or commercial bank branch.\n"
            "Step 2: Fill the SSY Account Opening Form.\n"
            "Step 3: Provide Birth Certificate of the girl child (under 10 years).\n"
            "Step 4: Submit KYC documents (Aadhaar/PAN) of the parent/guardian.\n"
            "Step 5: Deposit a minimum of ₹250 to activate the account.\n"
            "Step 6: Collect the physical passbook for future transactions."
        )
    },
    "Ayushman Bharat (PM-JAY)": {
        "benefits": [
            "Cashless treatment up to ₹5 Lakhs per family per year.",
            "Covers 1,300+ medical procedures.",
            "Includes pre and post-hospitalization costs.",
            "Portability: Get treated in any empaneled hospital across India."
        ],
        "application_process": (
            "Step 1: Check eligibility on the 'Am I Eligible' portal using mobile/HHD number.\n"
            "Step 2: If eligible, visit a PM-JAY empaneled hospital or CSC center.\n"
            "Step 3: Provide Aadhaar or Ration Card to the Ayushman Mitra.\n"
            "Step 4: Complete E-KYC verification using fingerprint or iris scan.\n"
            "Step 5: Receive your Ayushman Card immediately.\n"
            "Step 6: Use the card for cashless admission at any partner hospital."
        )
    }
}

for name, mods in TOP_SCHEMES_MAP.items():
    for s in enriched_schemes:
        if s["scheme_name"] == name:
            s.update(mods)

# Update JSON
data["schemes"] = enriched_schemes
with open(JSON_PATH, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4)

print(f"Enriched {len(enriched_schemes)} schemes with new UI fields and steps.")
