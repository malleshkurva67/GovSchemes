import json
import os
import pandas as pd

BASE_DIR = r"c:\Users\Venu\OneDrive\Desktop\GovtOfSchemes"
JSON_PATH = os.path.join(BASE_DIR, "database", "cached_schemes.json")
CSV_PATH = os.path.join(BASE_DIR, "database", "schemes_master.csv")

# Batch 1: Farmer & Women (16 schemes)
BATCH_1 = [
    # --- FARMER SCHEMES ---
    {
        "scheme_name": "PM Kisan Samman Nidhi",
        "category": "Agriculture",
        "state": "National",
        "beneficiary": "Small and Marginal Farmers",
        "keywords": "pm kisan, income support, farmer 6000, installment, agriculture fund",
        "short_description": "Direct income support of ₹6,000 per year to landholding farmer families.",
        "objective": "To supplement the financial needs of farmers for procuring agricultural inputs and ensuring proper crop health.",
        "benefits": "₹6,000 per year, paid in 3 equal installments of ₹2,000 directly to bank accounts via DBT.",
        "eligibility": "Landholding farmer families with cultivable land in their names.",
        "exclusions": "Institutional landholders, government employees, professionals (doctors, lawyers), and income tax payers.",
        "documents_required": "Aadhaar Card, Bank Account Details, Land Ownership Proof (Pattadar Passbook), Aadhaar-linked mobile number.",
        "application_process": "Apply via PM-Kisan portal (pmkisan.gov.in), Common Service Centres (CSCs), or Revenue Officers.",
        "faqs": "Q: Is there a land limit? A: Initially 2 hectares, now extended to all. Q: How to check status? A: Use 'Beneficiary Status' on portal.",
        "important_dates": "1st installment: April-July; 2nd: Aug-Nov; 3rd: Dec-March.",
        "helpline": "155261 / 1800-115-526",
        "official_website": "https://pmkisan.gov.in/",
        "income_limit": "None (but tax payers excluded)",
        "age_limit": "None",
        "gender_restrictions": "None",
        "application_mode": "Online & Offline"
    },
    {
        "scheme_name": "Kisan Credit Card (KCC)",
        "category": "Agriculture",
        "state": "National",
        "beneficiary": "All Farmers (Owners/Tenants)",
        "keywords": "kcc, agriculture loan, low interest credit, kisan card, farm credit",
        "short_description": "Timely and adequate credit support to farmers for cultivation and other needs.",
        "objective": "To provide adequate and timely credit support from the banking system under a single window.",
        "benefits": "Short term credit for crops, post-harvest costs, and animal husbandry at 4% effective interest (after subvention).",
        "eligibility": "Owner cultivators, tenant farmers, oral lessees, sharecroppers, and Self Help Groups.",
        "exclusions": "Wilful defaulters of previous loans.",
        "documents_required": "ID Proof, Address Proof, Land Record Documents, Passport size photographs.",
        "application_process": "Approach any commercial or cooperative bank branch with land documents.",
        "faqs": "Q: What is the card validity? A: 5 years with annual review.",
        "important_dates": "Renewable every year based on crop performance.",
        "helpline": "1800-180-1551",
        "official_website": "https://www.myscheme.gov.in/schemes/kcc",
        "application_mode": "Offline"
    },
    {
        "scheme_name": "Rythu Bandhu",
        "category": "Agriculture",
        "state": "Telangana",
        "beneficiary": "Landowning Farmers",
        "keywords": "telangana farmer, investment support, rythu bandhu, ts agriculture",
        "short_description": "Investment support of ₹5,000 per acre per season to Telangana farmers.",
        "objective": "To provide investment support for agriculture and horticulture crops by way of a grant.",
        "benefits": "₹5,000 per acre per season (Kharif/Rabi), totaling ₹10,000 per year per acre.",
        "eligibility": "Resident landholding farmers of Telangana state.",
        "exclusions": "Tenant farmers and commercial landholdings.",
        "documents_required": "Pattadar Passbook, Aadhaar Card, Bank Account details.",
        "application_process": "Automatic inclusion based on Dharani portal land records; new owners contact AO.",
        "faqs": "Q: Is there a land cap? A: No, benefit is per acre.",
        "important_dates": "Dispersed in June and December each year.",
        "helpline": "1800-425-1660",
        "official_website": "https://rythubandhu.telangana.gov.in/",
        "state_specific_notes": "Only applicable within Telangana state borders."
    },
    {
        "scheme_name": "YSR Rythu Bharosa",
        "category": "Agriculture",
        "state": "Andhra Pradesh",
        "beneficiary": "Farmers & Tenant Farmers",
        "keywords": "andhra farmer, rythu bharosa, ap agriculture, investment grant",
        "short_description": "Annual financial assistance of ₹13,500 to AP farmers including tenant farmers.",
        "objective": "To provide investment support and ensure income security for small, marginal, and tenant farmers.",
        "benefits": "₹13,500 per year (includes ₹6,000 from PM-Kisan) paid in three installments.",
        "eligibility": "Permanent residents of AP, landless tenant farmers from SC/ST/BC categories also eligible.",
        "exclusions": "Institutional landholders and government pensioners.",
        "documents_required": "Adangal/1B records, Aadhaar-linked Bank Account, Rice Card.",
        "application_process": "Verified lists displayed at Rythu Bharosa Kendras (RBKs).",
        "helpline": "1902",
        "official_website": "https://rythubharosa.ap.gov.in/",
        "state_specific_notes": "Special focus on supporting tenant cultivators."
    },
    {
        "scheme_name": "PM Fasal Bima Yojana",
        "category": "Agriculture",
        "state": "National",
        "beneficiary": "All Farmers",
        "keywords": "crop insurance, fasal bima, crop loss protection, disaster relief",
        "short_description": "Comprehensive insurance coverage against crop loss due to natural calamities.",
        "objective": "To provide insurance coverage and financial support to farmers in the event of failure of any of the notified crops.",
        "benefits": "Low premium (2% Kharif, 1.5% Rabi), fast claim settlement through technology.",
        "eligibility": "All farmers growing notified crops in notified areas, including sharecroppers.",
        "documents_required": "Land records, Sowing certificate, Bank passbook, ID proof.",
        "application_process": "Apply via CSCs, Bank branches, or PMFBY portal.",
        "faqs": "Q: Is it mandatory? A: Voluntary for all farmers now.",
        "official_website": "https://pmfby.gov.in/",
        "application_mode": "Online & Offline"
    },
    {
        "scheme_name": "Soil Health Card Scheme",
        "category": "Agriculture",
        "state": "National",
        "beneficiary": "All Farmers",
        "keywords": "soil test, fertilizer recommendation, agriculture science, soil nutrients",
        "short_description": "Provides nutrient status of soil and recommendation on fertilizer dosage.",
        "objective": "To help farmers improve productivity through wise use of fertilizers based on soil health tests.",
        "benefits": "Field-specific report of soil nutrients and tailored fertilizer advice for 6 crops.",
        "eligibility": "All farmers in the country.",
        "documents_required": "Aadhaar Card, Mobile Number.",
        "application_process": "Samples collected by state agriculture dept, card issues every 2 years.",
        "official_website": "https://soilhealth.dac.gov.in/"
    },
    {
        "scheme_name": "PM Krishi Sinchai Yojana",
        "category": "Agriculture",
        "state": "National",
        "beneficiary": "Farmers with Cultivable Land",
        "keywords": "irrigation, drip irrigation, water conservation, more crop per drop",
        "short_description": "Grants for irrigation infrastructure and efficient water management.",
        "objective": "To achieve convergence of investment in irrigation at the field level and expand cultivable area.",
        "benefits": "Subsidies for micro-irrigation systems (drip/sprinkler) and watershed development.",
        "eligibility": "Farmers, members of SHGs, and cooperative societies.",
        "documents_required": "Land documents, Aadhaar, Bank Details.",
        "application_process": "Contact local District Irrigation Plan (DIP) office.",
        "official_website": "https://pmksy.gov.in/"
    },
    {
        "scheme_name": "e-NAM",
        "category": "Agriculture",
        "state": "National",
        "beneficiary": "Farmers, Traders, FPOs",
        "keywords": "agriculture market, online trading, mandi, price discovery",
        "short_description": "Online trading platform for agricultural commodities in India.",
        "objective": "To create a unified national market for agricultural commodities.",
        "benefits": "Better price discovery, transparent bidding, and direct payment to farmers.",
        "eligibility": "Farmers registered with APMC mandis.",
        "application_process": "Register online at enam.gov.in or through local mandi office.",
        "official_website": "https://www.enam.gov.in/"
    },

    # --- WOMEN SCHEMES ---
    {
        "scheme_name": "Sukanya Samriddhi Yojana",
        "category": "Women",
        "state": "National",
        "beneficiary": "Girl Child (under 10 years)",
        "keywords": "girl child saving, ssy, higher education fund, small savings",
        "short_description": "Small deposit scheme for the girl child to secure her future.",
        "objective": "To ensure the financial security of the girl child for her education and marriage.",
        "benefits": "High interest rate (8.2%), Tax benefits under 80C, Account matures at 21 years.",
        "eligibility": "Parents of a girl child aged 10 or less.",
        "exclusions": "More than 2 daughters (unless twins/triplets).",
        "documents_required": "Birth Certificate of Girl Child, Aadhaar of parent, Photo.",
        "application_process": "Open at any Post Office or commercial bank branch.",
        "faqs": "Q: Minimum deposit? A: ₹250 per year.",
        "official_website": "https://www.nsiindia.gov.in/",
        "age_limit": "Child < 10 years",
        "gender_restrictions": "Female Only"
    },
    {
        "scheme_name": "PM Mudra Yojana (for Women)",
        "category": "Finance",
        "state": "National",
        "beneficiary": "Women Entrepreneurs",
        "keywords": "women loan, business startup, mudra, micro finance",
        "short_description": "Collateral-free loans up to ₹10 Lakhs for women-led small businesses.",
        "objective": "To provide funding to the non-corporate, non-farm sector small/micro enterprises.",
        "benefits": "No collateral, low interest, Shishu (up to 50k), Kishore (5L), Tarun (10L) categories.",
        "eligibility": "Women aged 18-65 starting or expanding a business.",
        "documents_required": "Business Plan, ID Proof, Proof of business address.",
        "application_process": "Apply via commercial, regional, or cooperative banks.",
        "official_website": "https://www.mudra.org.in/"
    },
    {
        "scheme_name": "Lakhpati Didi",
        "category": "Women",
        "state": "National",
        "beneficiary": "Rural Women in SHGs",
        "keywords": "women income, self help group, livelihood training, micro enterprise",
        "short_description": "Skill development for women to earn at least ₹1 Lakh per year.",
        "objective": "To empower 3 crore rural women by providing them with skill-based training and income opportunities.",
        "benefits": "Training in drone flying, plumbing, LED making, and financial literacy.",
        "eligibility": "Active members of Self Help Groups (SHGs).",
        "application_process": "Program implemented through National Rural Livelihoods Mission (NRLM).",
        "official_website": "https://daynrlm.gov.in/"
    },
    {
        "scheme_name": "Stand-Up India",
        "category": "Employment",
        "state": "National",
        "beneficiary": "Women & SC/ST Entrepreneurs",
        "keywords": "entrepreneurship, startup loan, greenfield project, women business",
        "short_description": "Loans for setting up greenfield enterprises by women/SC/ST.",
        "objective": "To facilitate bank loans between ₹10 Lakhs and ₹1 Crore to at least one SC/ST and one woman borrower per bank branch.",
        "benefits": "Subsidized interest, repayment up to 7 years, composite loan for machinery/capital.",
        "eligibility": "Women or SC/ST individuals aged 18+; must be a new (greenfield) project.",
        "documents_required": "Detailed Project Report (DPR), ID Proof, Address Proof.",
        "application_process": "Apply online via Stand-Up India portal or visit any bank branch.",
        "official_website": "https://www.standupmitra.in/"
    },
    {
        "scheme_name": "PM Matru Vandana Yojana",
        "category": "Health",
        "state": "National",
        "beneficiary": "Pregnant & Lactating Mothers",
        "keywords": "maternity benefit, pmmvy, mother health, pregnancy grant",
        "short_description": "Condition cash transfer for pregnant women and lactating mothers.",
        "objective": "To provide compensation for wage loss during pregnancy and ensure safe delivery.",
        "benefits": "Cash incentive of ₹5,000 for the first child (in 3 installments).",
        "eligibility": "Pregnant/Lactating women for their first living child.",
        "exclusions": "Government employees or those receiving similar benefits.",
        "documents_required": "MCP Card, Aadhaar, Bank Details, Pregnancy Proof.",
        "application_process": "Register at Anganwadi Centres or nearby health facilities.",
        "official_website": "https://pmmvy-cas.nic.in/"
    },
    {
        "scheme_name": "PM Ujjwala Yojana",
        "category": "Women",
        "state": "National",
        "beneficiary": "BPL Women Households",
        "keywords": "free gas connection, lpg subsidy, clean fuel, ujjwala",
        "short_description": "Free LPG connection to women belonging to BPL households.",
        "objective": "To provide clean cooking fuel to poor households and protect women's health.",
        "benefits": "Free first cylinder + stove + connection, continued subsidy on subsequent refills.",
        "eligibility": "Woman above 18 years from a BPL category household.",
        "documents_required": "Ration Card, BPL Certificate, Aadhaar, Photo.",
        "application_process": "Apply at local LPG distributorship or via PMUY portal.",
        "official_website": "https://www.pmuy.gov.in/"
    },
    {
        "scheme_name": "Namo Drone Didi",
        "category": "Women",
        "state": "National",
        "beneficiary": "Women SHG Members",
        "keywords": "drone pilot, agriculture drones, women skill, tech empowerment",
        "short_description": "Training rural women to operate drones for agricultural services.",
        "objective": "To modernize agriculture while providing high-tech livelihoods for rural women.",
        "benefits": "15-day drone pilot training and drone kits provided to clusters.",
        "eligibility": "Active women members of selected SHGs.",
        "application_process": "Candidates selected through district-level SHG federations.",
        "official_website": "https://pib.gov.in/PressReleasePage.aspx?PRID=1980838"
    },
    {
        "scheme_name": "Beti Bachao Beti Padhao",
        "category": "Women",
        "state": "National",
        "beneficiary": "Girl Children",
        "keywords": "women education, girl survival, bbbp, gender equality",
        "short_description": "Initiative to prevent female foeticide and ensure girl's education.",
        "objective": "To improve the child sex ratio and promote education and survival of the girl child.",
        "benefits": "Awareness campaigns, district-level interventions, and integration with SSY for savings.",
        "eligibility": "All girl children in India.",
        "important_dates": "Launched on January 22, 2015.",
        "official_website": "https://wcd.nic.in/bbbp-schemes"
    }
]

# Write to a Python script that will be executed
print(f"Batch 1 contains {len(BATCH_1)} schemes.")

def update():
    # Load or Create JSON
    if os.path.exists(JSON_PATH):
        try:
            with open(JSON_PATH, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except:
            data = {"schemes": []}
    else:
        data = {"schemes": []}

    if not isinstance(data, dict) or "schemes" not in data:
        data = {"schemes": []}

    # Integrate Batch 1
    data["schemes"] = BATCH_1 # Reset for the first batch as it's a "clean restart"
    
    with open(JSON_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)
        
    # Update CSV
    df = pd.DataFrame(BATCH_1)
    search_cols = ['scheme_name', 'category', 'state', 'beneficiary', 'keywords', 'short_description']
    df[search_cols].to_csv(CSV_PATH, index=False)
    
if __name__ == "__main__":
    update()
