import json
import os
import pandas as pd

BASE_DIR = r"c:\Users\Venu\OneDrive\Desktop\GovtOfSchemes"
JSON_PATH = os.path.join(BASE_DIR, "database", "cached_schemes.json")
CSV_PATH = os.path.join(BASE_DIR, "database", "schemes_master.csv")

# Batch 2: Student & Health (16 schemes)
BATCH_2 = [
    # --- STUDENT / SCHOLARSHIP SCHEMES ---
    {
        "scheme_name": "Pre-Matric Scholarship",
        "category": "Education",
        "state": "National",
        "beneficiary": "Students (Class 1-10)",
        "keywords": "school scholarship, pre-matric, minority scholarship, basic education fund",
        "short_description": "Financial assistance to students from minority/weaker sections in Class 1 to 10.",
        "objective": "To encourage parents from minority communities to send their school-going children to school and lighten their financial burden.",
        "benefits": "Admission fee, tuition fee, and maintenance allowance ranging from ₹100 to ₹600 per month.",
        "eligibility": "Students in Class 1-10 with at least 50% marks in previous exam; family income < ₹1 Lakh.",
        "documents_required": "Income Certificate, Caste Certificate, Marksheet, Bank Details, Photo.",
        "application_process": "Register on National Scholarship Portal (scholarships.gov.in).",
        "faqs": "Q: Can I apply for two scholarships? A: No, only one scholarship at a time.",
        "important_dates": "Applications usually open in July and close in October.",
        "helpline": "0120-6619540",
        "official_website": "https://scholarships.gov.in/"
    },
    {
        "scheme_name": "Post-Matric Scholarship",
        "category": "Education",
        "state": "National",
        "beneficiary": "College Students (Class 11 - PhD)",
        "keywords": "college scholarship, higher education fund, post-matric, degree scholarship",
        "short_description": "Financial aid for higher education from post-matric to PhD level.",
        "objective": "To provide financial assistance to students belonging to SC/ST/OBC/Minority categories for higher education.",
        "benefits": "Covers non-refundable fees, maintenance allowance, and book grants.",
        "eligibility": "Students in Class 11-12, Graduation, Post-Graduation, or PhD; family income < ₹2.5 Lakhs (varies by category).",
        "documents_required": "Caste/Income Certificate, Fee Receipt, Marksheet, Aadhaar-linked Bank Account.",
        "application_process": "Apply via National Scholarship Portal (NSP) or State-specific portals.",
        "official_website": "https://scholarships.gov.in/"
    },
    {
        "scheme_name": "Maulana Azad Scholarship",
        "category": "Education",
        "state": "National",
        "beneficiary": "Minority Girl Students",
        "keywords": "minority scholarship, girl student fund, higher studies for girls, maulana azad",
        "short_description": "Begum Hazrat Mahal National Scholarship for meritorious minority girls.",
        "objective": "To support the education of girl students belonging to Minority communities (Muslim, Christian, Sikh, etc.).",
        "benefits": "₹5,000 for Class 9 & 10, ₹6,000 for Class 11 & 12 per year.",
        "eligibility": "Girl students from minorities with at least 50% marks; family income < ₹2 Lakhs.",
        "documents_required": "Income Certificate, Community Certificate, Marksheet.",
        "application_process": "Apply on the Begum Hazrat Mahal National Scholarship portal.",
        "official_website": "https://scholarships.gov.in/",
        "gender_restrictions": "Female Only"
    },
    {
        "scheme_name": "Amma Vodi",
        "category": "Education",
        "state": "Andhra Pradesh",
        "beneficiary": "Mothers of School-going Children",
        "keywords": "ap education, mother fund, jagananna amma vodi, school incentive",
        "short_description": "₹15,000 annual assistance to mothers for their children's education in AP.",
        "objective": "To encourage mothers to send their children to school and reduce the dropout rate.",
        "benefits": "₹15,000 credited directly to the mother's bank account every year.",
        "eligibility": "Mothers from BPL families in Andhra Pradesh with children in Class 1-12; child must have 75% attendance.",
        "exclusions": "Government employees and income tax payers.",
        "documents_required": "Mother's Aadhaar, Child's School ID, Rice Card (BPL proof), Bank details.",
        "application_process": "Data collected via schools/colleges and verified at Village Secretariats.",
        "helpline": "1902",
        "official_website": "https://jaganannaammavodi.ap.gov.in/",
        "state_specific_notes": "One of the most comprehensive primary education support schemes in India."
    },
    {
        "scheme_name": "NMMSS (National Means-cum-Merit Scholarship)",
        "category": "Education",
        "state": "National",
        "beneficiary": "Classes 9-12 Students",
        "keywords": "merit scholarship, middle school talent, nmmss, student stipends",
        "short_description": "Scholarship for talented but underprivileged students from Class 9 to 12.",
        "objective": "To award scholarships to meritorious students of economically weaker sections to arrest their drop out at class 8.",
        "benefits": "₹12,000 per annum (₹1,000 per month) from Class 9 to 12.",
        "eligibility": "Students in Class 9 who cleared Class 8 with 55% marks and qualifying exam; family income < ₹3.5 Lakhs.",
        "application_process": "State-level examination conducted by SCERT; apply on NSP.",
        "official_website": "https://scholarships.gov.in/"
    },
    {
        "scheme_name": "Central Sector Scheme of Scholarship",
        "category": "Education",
        "state": "National",
        "beneficiary": "Colleges & University Students",
        "keywords": "merit scholarship university, central sector govt fund, college stipends",
        "short_description": "Merit scholarship for students in the top 20th percentile of Class 12.",
        "objective": "To provide financial assistance to meritorious students from low-income families to meet their day-to-day expenses while pursuing higher studies.",
        "benefits": "₹12,000 p.a. for Graduation, ₹20,000 p.a. for Post-Graduation.",
        "eligibility": "Above 80th percentile in Class 12 results; family income < ₹4.5 Lakhs.",
        "application_process": "Apply online on National Scholarship Portal after board results.",
        "official_website": "https://scholarships.gov.in/"
    },
    {
        "scheme_name": "Prime Minister Research Fellowship (PMRF)",
        "category": "Education",
        "state": "National",
        "beneficiary": "PhD Scholars",
        "keywords": "research fund, phd fellowship, pmrf, science and tech research",
        "short_description": "Fellowship for high-quality research in science and technology.",
        "objective": "To attract the best talent into research in technical fields (IITs, IISc, IISERs).",
        "benefits": "Fellowship ranging from ₹70,000 to ₹80,000 per month plus annual research grant of ₹2 Lakhs.",
        "eligibility": "Students in final year/completed B.Tech/M.Sc with high CGPA (8.0+) from recognized institutes.",
        "application_process": "Selection through a rigorous process including interviews at nodal institutes.",
        "official_website": "https://pmrf.in/"
    },
    {
        "scheme_name": "INSPIRE Scholarship",
        "category": "Education",
        "state": "National",
        "beneficiary": "Science Students (B.Sc/M.Sc)",
        "keywords": "science talent, dst inspire, scholarship for higher science, basic science fund",
        "short_description": "Scholarship for Higher Education (SHE) under the INSPIRE program.",
        "objective": "To attract talented youth to study basic and natural sciences at the college/university level.",
        "benefits": "₹80,000 per year (₹60k cash + ₹20k for summer projects).",
        "eligibility": "Top 1% in Class 12 board exams or top rankers in JEE/NEET pursuing Basic Sciences (B.Sc, M.Sc).",
        "application_process": "Apply on the INSPIRE DST online portal.",
        "official_website": "https://online-inspire.gov.in/"
    },

    # --- HEALTH SCHEMES ---
    {
        "scheme_name": "Ayushman Bharat (PM-JAY)",
        "category": "Health",
        "state": "National",
        "beneficiary": "Low-Income Households",
        "keywords": "health insurance, free medical, ayushman bharat, 5 lakh cover",
        "short_description": "World's largest government-funded health insurance scheme offering ₹5 Lakh cover.",
        "objective": "To provide financial protection against catastrophic health expenses for the bottom 40% of India's population.",
        "benefits": "Cashless hospitalization up to ₹5 Lakh per family per year for secondary/tertiary care.",
        "eligibility": "Families listed in SECC 2011 database; now expanded to all seniors 70+.",
        "documents_required": "Ayushman Card/PM-JAY Letter, Aadhaar, Ration Card.",
        "application_process": "Check eligibility on pmjay.gov.in; visit empaneled hospital with Aadhaar.",
        "faqs": "Q: Is there any family size limit? A: No, no limit on family size or age.",
        "helpline": "14555",
        "official_website": "https://pmjay.gov.in/"
    },
    {
        "scheme_name": "PM Jan Aushadhi Yojana",
        "category": "Health",
        "state": "National",
        "beneficiary": "All Citizens",
        "keywords": "generic medicine, cheap medicine, pmbi, medical shop govt",
        "short_description": "Providing quality generic medicines at affordable prices through special outlets.",
        "objective": "To reduce out-of-pocket expenses on medicines for the common man.",
        "benefits": "Generic medicines priced 50% to 90% lower than branded equivalents.",
        "eligibility": "Open to all citizens; anyone can buy from Jan Aushadhi Kendras.",
        "application_process": "Visit any 'Pradhan Mantri Bhartiya Janaushadhi Kendra' with a doctor's prescription.",
        "official_website": "http://janaushadhi.gov.in/"
    },
    {
        "scheme_name": "National Health Mission (NHM)",
        "category": "Health",
        "state": "National",
        "beneficiary": "Rural & Urban Population",
        "keywords": "public health, rural health care, reproductive health, nhm",
        "short_description": "Consolidated mission for rural and urban healthcare delivery.",
        "objective": "To provide universal access to equitable, affordable and quality health care services which are accountable and responsive to people's needs.",
        "benefits": "Free medicine and diagnostic services in public health facilities, maternal and child health support.",
        "eligibility": "All citizens, focus on rural poor.",
        "official_website": "https://nhm.gov.in/"
    },
    {
        "scheme_name": "Rashtriya Swasthya Bima Yojana (RSBY)",
        "category": "Health",
        "state": "National",
        "beneficiary": "Unorganized Sector Workers",
        "keywords": "worker health insurance, bpl health care, rsby card, migrant health",
        "short_description": "Health insurance for BPL families and unorganized sector workers.",
        "objective": "To provide financial protection to unorganized sector workers and their families in case of health issues requiring hospitalization.",
        "benefits": "Health cover up to ₹30,000 per family per year for a family of five.",
        "eligibility": "BPL workers in the unorganized sector.",
        "documents_required": "Smart Card (issued under RSBY).",
        "official_website": "https://www.india.gov.in/spotlight/rashtriya-swasthya-bima-yojana"
    },
    {
        "scheme_name": "Mission Indradhanush",
        "category": "Health",
        "state": "National",
        "beneficiary": "Children (under 2) & Pregnant Women",
        "keywords": "vaccination, child immunization, free vaccine, polio measles vaccine",
        "short_description": "Intense vaccination program to ensure full immunization for children.",
        "objective": "To achieve full immunization coverage of all children and pregnant women by 2020 (and beyond).",
        "benefits": "Free vaccination against 12 vaccine-preventable diseases (TB, Polio, Hepatitis, etc.).",
        "eligibility": "Children under 2 years and all pregnant women.",
        "application_process": "Available at public health centres and during routine immunization days.",
        "official_website": "https://mohfw.gov.in/"
    },
    {
        "scheme_name": "PM Swasthya Suraksha Yojana (PMSSY)",
        "category": "Health",
        "state": "National",
        "beneficiary": "General Public",
        "keywords": "aiims setup, health infrastructure, specialized medical care, pmssy",
        "short_description": "Setting up medical institutes like AIIMS and upgrading state govt colleges.",
        "objective": "Correcting regional imbalances in the availability of affordable/reliable tertiary healthcare services.",
        "benefits": "Access to high-quality tertiary care (like AIIMS) and medical education.",
        "eligibility": "General Public (for treatment); Students (for education via NEET).",
        "official_website": "https://pmssy.mohfw.gov.in/"
    },
    {
        "scheme_name": "National TB Elimination Program (NTEP)",
        "category": "Health",
        "state": "National",
        "beneficiary": "TB Patients",
        "keywords": "tb treatment, nikshay portal, free tb medicine, dots",
        "short_description": "Free diagnosis and treatment for Tuberculosis in India.",
        "objective": "To achieve a TB-free India by 2025.",
        "benefits": "Free diagnostic tests, long-term medication (DOTS), and ₹500/month nutritional support (Nikshay Poshan Yojana).",
        "eligibility": "Any person diagnosed with Tuberculosis.",
        "helpline": "1800-11-6666",
        "official_website": "https://nikshay.in/"
    },
    {
        "scheme_name": "PM-ABHIM",
        "category": "Health",
        "state": "National",
        "beneficiary": "General Public",
        "keywords": "health infrastructure, epidemic prep, digital health, pm-abhim",
        "short_description": "PM Ayushman Bharat Health Infrastructure Mission.",
        "objective": "To fill gaps in public health infrastructure and strengthen disease surveillance.",
        "benefits": "Establishment of health labs, critical care hospital blocks, and health & wellness centers.",
        "official_website": "https://pmabhim.mohfw.gov.in/"
    }
]

def update_batch_2():
    if not os.path.exists(JSON_PATH):
        return
    
    with open(JSON_PATH, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Append Batch 2 to the existing list
    data["schemes"].extend(BATCH_2)
    
    with open(JSON_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)
        
    # Update CSV (append)
    df_new = pd.DataFrame(BATCH_2)
    search_cols = ['scheme_name', 'category', 'state', 'beneficiary', 'keywords', 'short_description']
    df_new[search_cols].to_csv(CSV_PATH, mode='a', header=False, index=False)
    
    print(f"Batch 2 integrated: {len(BATCH_2)} schemes added.")

if __name__ == "__main__":
    update_batch_2()
