import json
import os
import pandas as pd

BASE_DIR = r"c:\Users\Venu\OneDrive\Desktop\GovtOfSchemes"
JSON_PATH = os.path.join(BASE_DIR, "database", "cached_schemes.json")
CSV_PATH = os.path.join(BASE_DIR, "database", "schemes_master.csv")

# Batch 3: Housing & Senior Citizen (16 schemes)
BATCH_3 = [
    # --- HOUSING SCHEMES ---
    {
        "scheme_name": "Pradhan Mantri Awas Yojana - Urban (PMAY-U)",
        "category": "Housing",
        "state": "National",
        "beneficiary": "Urban Poor",
        "keywords": "urban house, city home, pmay urban, home subsidy, low income housing",
        "short_description": "Affordable housing for the urban poor through subsidies and direct aid.",
        "objective": "To ensure 'Housing for All' in urban areas by providing pucca houses to all eligible families.",
        "benefits": "Interest subsidy up to 6.5% on home loans, direct grant of ₹1.5 Lakh for construction, and in-situ slum redevelopment.",
        "eligibility": "EWS, LIG, and MIG families; beneficiary family should not own a pucca house in India.",
        "documents_required": "Aadhaar Card, Income Certificate, Bank Details, Affidavit of non-ownership of house.",
        "application_process": "Register online at pmaymis.gov.in or apply through Urban Local Bodies (ULBs).",
        "faqs": "Q: Can I apply if I already have land? A: Yes, under BLC (Beneficiary Led Construction) component.",
        "helpline": "1800-11-3377",
        "official_website": "https://pmay-urban.gov.in/"
    },
    {
        "scheme_name": "Pradhan Mantri Awas Yojana - Gramin (PMAY-G)",
        "category": "Housing",
        "state": "National",
        "beneficiary": "Rural Poor",
        "keywords": "rural house, village home, pmay gramin, construction grant, pmax",
        "short_description": "Providing pucca houses with basic amenities to rural households.",
        "objective": "To provide a pucca house with basic amenities to all houseless householders and those households living in kutcha and dilapidated houses.",
        "benefits": "Direct grant of ₹1.2 Lakh (Plains) or ₹1.3 Lakh (Hilly/Difficult areas) for house construction.",
        "eligibility": "Families listed in SECC 2011; focus on SC/ST, manual scavengers, and bonded laborers.",
        "documents_required": "Aadhaar, Bank Account, MGNREGA Job Card Number, Swachh Bharat Mission Number.",
        "application_process": "Identification via village gram sabhas based on SECC data; no separate application for many.",
        "important_dates": "Phased implementation targeting specific completion years.",
        "official_website": "https://pmayg.nic.in/"
    },
    {
        "scheme_name": "CLSS (Credit Linked Subsidy Scheme)",
        "category": "Housing",
        "state": "National",
        "beneficiary": "Middle Income Groups (MIG)",
        "keywords": "home loan subsidy, clss, mortgage interest relief, middle class housing",
        "short_description": "Interest subsidy on home loans for purchase/construction/extension of houses.",
        "objective": "To expand institutional credit flow to the housing needs of urban poor and middle-income groups.",
        "benefits": "Interest subsidy ranging from 3% to 6.5% for loans up to ₹12 Lakhs.",
        "eligibility": "Families with annual income up to ₹18 Lakhs; first-time homebuyers only.",
        "application_process": "Apply through Primary Lending Institutions (Banks, HFCs).",
        "faqs": "Q: Is Aadhaar mandatory? A: Yes, for all family members.",
        "official_website": "https://pmay-urban.gov.in/clss"
    },
    {
        "scheme_name": "DDHAY (Deen Dayal Awas Yojana)",
        "category": "Housing",
        "state": "Haryana",
        "beneficiary": "EWS & LIG families",
        "keywords": "affordable plots, haryana housing, low cost land, housing for all haryana",
        "short_description": "Affordable plotted housing policy for low and middle-income groups in Haryana.",
        "objective": "To encourage the development of high density plotted colonies in low and medium potential towns of Haryana.",
        "benefits": "Availability of smaller, affordable plots with subsidized development charges.",
        "eligibility": "Income based; preference to Haryana residents.",
        "state_specific_notes": "Implemented by the Haryana Town and Country Planning department."
    },
    {
        "scheme_name": "Rajiv Awas Yojana",
        "category": "Housing",
        "state": "National",
        "beneficiary": "Slum Dwellers",
        "keywords": "slum free india, urban renewal, ray housing, city slum redevelopment",
        "short_description": "Scheme for a Slum-Free India by providing property rights and housing.",
        "objective": "To bring existing slums within the formal system and enable them to avail of the same level of basic amenities.",
        "benefits": "Financial support for in-situ redevelopment of slums and provision of civic infrastructure.",
        "official_website": "https://mohua.gov.in/"
    },
    {
        "scheme_name": "Affordable Rental Housing Complexes (ARHC)",
        "category": "Housing",
        "state": "National",
        "beneficiary": "Urban Migrants & Labor",
        "keywords": "rental housing, worker hostel, migrant home city, affordable rent",
        "short_description": "Providing ease of living to urban migrants/poor through affordable rental housing.",
        "objective": "To provide dignified living to urban migrants/poor near their workplace.",
        "benefits": "Affordable rental units with basic amenities (water, electricity) managed by private/public entities.",
        "eligibility": "Urban migrants and poor from EWS/LIG categories working in cities.",
        "application_process": "Registration through local ARHC portal or employer tie-ups.",
        "official_website": "https://arhc.mohua.gov.in/"
    },
    {
        "scheme_name": "Double Bedroom Housing (Telangana)",
        "category": "Housing",
        "state": "Telangana",
        "beneficiary": "BPL Families in TG",
        "keywords": "2bhk scheme, telangana housing, free house ts, jagananna houses",
        "short_description": "Providing ₹5-₹8 Lakh worth high-quality 2BHK houses for free to poor families.",
        "objective": "To provide dignified housing to the poor in Telangana without any cost to the beneficiary.",
        "benefits": "Complete house of 560 sq.ft with 2 bedrooms, kitchen, and bathroom; no beneficiary contribution.",
        "eligibility": "Resident of Telangana with a valid BPL food security card.",
        "documents_required": "Aadhaar, Food Security Card, Photo.",
        "application_process": "Apply via Meeseva centres or the District Collectorate.",
        "official_website": "https://2bhk.telangana.gov.in/",
        "state_specific_notes": "Largest dignity housing project in India."
    },
    {
        "scheme_name": "YSR Jagananna Housing (AP)",
        "category": "Housing",
        "state": "Andhra Pradesh",
        "beneficiary": "BPL Families in AP",
        "keywords": "ap housing, navaratnalu, pedalandariki illu, house site distribution",
        "short_description": "Distribution of house sites and financial aid for construction in AP.",
        "objective": "To provide shelter to all poor families in Andhra Pradesh by distributing land and construction funds.",
        "benefits": "Free house sites (land) and ₹1.8 Lakh financial assistance for construction.",
        "eligibility": "Residents of AP with White Ration Card (BPL).",
        "documents_required": "Aadhaar, Rice Card, Income Certificate.",
        "application_process": "Handled through Village/Ward Secretariats.",
        "official_website": "https://housing.ap.gov.in/"
    },

    # --- SENIOR CITIZEN SCHEMES ---
    {
        "scheme_name": "Indira Gandhi National Old Age Pension (IGNOAPS)",
        "category": "Senior Citizen",
        "state": "National",
        "beneficiary": "BPL Seniors (60+)",
        "keywords": "old age pension, social security, govt pension poor, nsap",
        "short_description": "Monthly pension for senior citizens belonging to BPL families.",
        "objective": "To provide social security to elderly people who have little or no regular source of income.",
        "benefits": "₹200 - ₹500 per month (varies by age and state contribution).",
        "eligibility": "Citizens aged 60+ living below the poverty line.",
        "documents_required": "BPL Proof, Age Proof (Aadhaar), Bank Details.",
        "application_process": "Apply via local Panchayat/Municipal office or Social Welfare Dept.",
        "official_website": "https://nsap.nic.in/"
    },
    {
        "scheme_name": "PM Vaya Vandana Yojana",
        "category": "Finance",
        "state": "National",
        "beneficiary": "Senior Citizens (60+)",
        "keywords": "lic pension, senior saving, assured return, retirement income",
        "short_description": "Pension scheme for senior citizens with assured rate of return.",
        "objective": "To protect elderly persons against a future fall in their interest income due to uncertain market conditions.",
        "benefits": "Guaranteed 7.4% annual return for 10 years; monthly pension payouts.",
        "eligibility": "Indian citizens aged 60 years and above.",
        "documents_required": "Aadhaar, PAN Card, Bank Details.",
        "application_process": "Apply through Life Insurance Corporation (LIC) of India.",
        "important_dates": "Last date to join was March 31, 2023 (new phases may be announced).",
        "official_website": "https://www.licindia.in/"
    },
    {
        "scheme_name": "Senior Citizen Savings Scheme (SCSS)",
        "category": "Finance",
        "state": "National",
        "beneficiary": "Senior Citizens (60+)",
        "keywords": "post office saving, senior deposit, high interest saving, retirement fund",
        "short_description": "Government-backed savings instrument with high interest for retirees.",
        "objective": "To ensure a high rate of interest and capital security for senior citizens.",
        "benefits": "Interest rate (8.2%), quarterly interest payouts, tax benefits under 80C.",
        "eligibility": "Individual aged 60+, or 55+ for retired defense personnel.",
        "documents_required": "PAN, Aadhaar, Proof of Retirement (if under 60).",
        "application_process": "Open at any Post Office or commercial bank branch.",
        "official_website": "https://www.nsiindia.gov.in/"
    },
    {
        "scheme_name": "Rashtriya Vayoshri Yojana",
        "category": "Senior Citizen",
        "state": "National",
        "beneficiary": "Seniors with Disabilities",
        "keywords": "walking aids, hearing aids, free physical help seniors, alimco",
        "short_description": "Free physical aids and assisted living devices for BPL senior citizens.",
        "objective": "To provide senior citizens suffering from age-related disabilities with free devices to restore their body functions.",
        "benefits": "Free Wheelchairs, Walking sticks, Hearing aids, Spectacles, and Dentures.",
        "eligibility": "Senior citizens (60+) belonging to BPL category or monthly income < ₹15,000.",
        "documents_required": "Disability Certificate, BPL Proof, Aadhaar.",
        "application_process": "Camps organized by ALIMCO or Social Welfare Dept.",
        "official_website": "https://socialjustice.gov.in/"
    },
    {
        "scheme_name": "Varishtha Pension Bima Yojana",
        "category": "Finance",
        "state": "National",
        "beneficiary": "Senior Citizens",
        "keywords": "vpby, life long pension, guaranteed income senior",
        "short_description": "Single premium pension scheme for senior citizens (handled by LIC).",
        "objective": "To provide social security to elderly and an assured rate of return on their savings.",
        "benefits": "Life-long pension based on the single premium amount; guaranteed 8-9% return.",
        "eligibility": "Seniors aged 60 years and above.",
        "official_website": "https://www.licindia.in/"
    },
    {
        "scheme_name": "Reverse Mortgage Loan Scheme",
        "category": "Finance",
        "state": "National",
        "beneficiary": "Home-owning Seniors",
        "keywords": "mortgage for senior, home asset cash, retirement loan",
        "short_description": "Monthly income for seniors by mortgaging their residential property.",
        "objective": "To help senior citizens convert their home equity into cash flow to meet daily expenses.",
        "benefits": "Periodic payments from banks while continuing to live in the house; no repayment required during life.",
        "eligibility": "60+ years (single) or 58+ years (couple); must own a house.",
        "application_process": "Approach major public or private sector banks.",
        "official_website": "https://www.nhb.org.in/"
    },
    {
        "scheme_name": "Vayoshreshtha Samman",
        "category": "Senior Citizen",
        "state": "National",
        "beneficiary": "Eminent Senior Citizens",
        "keywords": "senior award, national honor elderly, ministry of social justice",
        "short_description": "National awards for senior citizens and institutions for excellence.",
        "objective": "To recognize the contribution made by senior citizens to society and the nation.",
        "benefits": "Cash award, citation, and national recognition presented on Oct 1 (Intl Day of Older Persons).",
        "official_website": "https://socialjustice.gov.in/"
    },
    {
        "scheme_name": "Annapurna Scheme",
        "category": "Senior Citizen",
        "state": "National",
        "beneficiary": "Destitute Seniors",
        "keywords": "free food seniors, rice for elderly, food security nsap",
        "short_description": "10 kg of free food grains (rice/wheat) per month to eligible seniors.",
        "objective": "To provide food security to those senior citizens who, though eligible, have remained uncovered under the NOAPS.",
        "benefits": "10 kg of food grains free of cost every month.",
        "eligibility": "Senior citizens (65+) not receiving NOAPS pension.",
        "application_process": "Handled by State Food and Civil Supplies Department.",
        "official_website": "https://nsap.nic.in/"
    }
]

def update_batch_3():
    if not os.path.exists(JSON_PATH):
        return
    
    with open(JSON_PATH, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    data["schemes"].extend(BATCH_3)
    
    with open(JSON_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)
        
    df_new = pd.DataFrame(BATCH_3)
    search_cols = ['scheme_name', 'category', 'state', 'beneficiary', 'keywords', 'short_description']
    df_new[search_cols].to_csv(CSV_PATH, mode='a', header=False, index=False)
    
    print(f"Batch 3 integrated: {len(BATCH_3)} schemes added.")

if __name__ == "__main__":
    update_batch_3()
