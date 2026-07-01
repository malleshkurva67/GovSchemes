import json
import os
import pandas as pd

BASE_DIR = r"c:\Users\Venu\OneDrive\Desktop\GovtOfSchemes"
JSON_PATH = os.path.join(BASE_DIR, "database", "cached_schemes.json")
CSV_PATH = os.path.join(BASE_DIR, "database", "schemes_master.csv")

# Batch 4: Employment & Finance (16 schemes)
BATCH_4 = [
    # --- EMPLOYMENT / SKILL DEVELOPMENT SCHEMES ---
    {
        "scheme_name": "MGNREGA (Rural Employment)",
        "category": "Employment",
        "state": "National",
        "beneficiary": "Rural Households",
        "keywords": "100 days work, rural employment guarantee, unskilled labor, village job card",
        "short_description": "Guarantees 100 days of wage employment in a financial year to rural households.",
        "objective": "To enhance livelihood security in rural areas by providing at least 100 days of guaranteed wage employment.",
        "benefits": "Guaranteed wages for unskilled manual work; unemployment allowance if work is not provided within 15 days.",
        "eligibility": "Adult members of rural households willing to do unskilled manual work.",
        "documents_required": "Job Card (issued by Gram Panchayat), Aadhaar Card, Bank Account.",
        "application_process": "Register at Gram Panchayat to get a Job Card; apply for work whenever needed.",
        "faqs": "Q: What kind of work? A: Water conservation, land development, rural connectivity.",
        "important_dates": "Ongoing throughout the year; peak demand in non-harvest seasons.",
        "helpline": "1800-110-707",
        "official_website": "https://nrega.nic.in/"
    },
    {
        "scheme_name": "PM Kaushal Vikas Yojana (PMKVY)",
        "category": "Employment",
        "state": "National",
        "beneficiary": "Youth (15-45)",
        "keywords": "skill training, certificate course, job training, youth employment, pmkvy",
        "short_description": "Flagship skill certification scheme to enable youth to take up industry-relevant training.",
        "objective": "To encourage and promote skill development by providing free short-term skill training and incentivizing them with reward money.",
        "benefits": "Free skill training, assessment and certification, job placement support, and ₹8,000 cash reward (in some versions).",
        "eligibility": "Indian youth (15-45 years) who are school/college dropouts or unemployed.",
        "documents_required": "Aadhaar Card, Educational Certificates, Photo, Bank Details.",
        "application_process": "Register at pmkvyofficial.org or visit the nearest PMKK (Pradhan Mantri Kaushal Kendra).",
        "official_website": "https://www.pmkvyofficial.org/"
    },
    {
        "scheme_name": "DDU-GKY",
        "category": "Employment",
        "state": "National",
        "beneficiary": "Rural Youth",
        "keywords": "rural skill, ddu-gky, placement training, village youth jobs",
        "short_description": "Placement linked skill training program for rural poor youth.",
        "objective": "To transform rural poor youth into an economically independent and globally relevant workforce.",
        "benefits": "100% free residential/non-residential training, uniform, books, and guaranteed placement (min 70% candidates).",
        "eligibility": "Rural youth aged 15-35 years (up to 45 for SC/ST/Women/PWD); must have a BPL proof.",
        "documents_required": "BPL Proof (Rice Card), Aadhaar, Age Proof, Education Certificate.",
        "application_process": "Apply via local Kaushal Panjee portal or contact district project managers.",
        "official_website": "https://ddugky.gov.in/"
    },
    {
        "scheme_name": "PM Employment Generation Programme (PMEGP)",
        "category": "Employment",
        "state": "National",
        "beneficiary": "Aspiring Entrepreneurs",
        "keywords": "business loan subsidy, pmegp, startup fund, manufacturing loan",
        "short_description": "Credit-linked subsidy scheme for setting up new micro-enterprises.",
        "objective": "To generate employment opportunities in rural as well as urban areas through setting up of new self-employment projects.",
        "benefits": "Subsidy ranging from 15% to 35% of the project cost; loans up to ₹50 Lakhs (manufacturing) and ₹20 Lakhs (service).",
        "eligibility": "Any individual above 18 years; at least VIII standard pass for large projects.",
        "documents_required": "Detailed Project Report (DPR), Caste Certificate, Academic Certificate, Aadhaar.",
        "application_process": "Apply online via KVIC PMEGP portal.",
        "official_website": "https://www.kviconline.gov.in/pmegpeportal/"
    },
    {
        "scheme_name": "PM SVANidhi",
        "category": "Employment",
        "state": "National",
        "beneficiary": "Street Vendors",
        "keywords": "street vendor loan, svanidhi, working capital, small business help",
        "short_description": "Micro-credit facility for street vendors to restart their livelihoods.",
        "objective": "To provide working capital loans to street vendors who were impacted by the pandemic.",
        "benefits": "Interest-free working capital loan up to ₹10,000 (1st term), ₹20,000 (2nd), and ₹50,000 (3rd); cashback on digital transactions.",
        "eligibility": "Street vendors in urban areas with an ID card/Certificate of Vending.",
        "documents_required": "Certificate of Vending, Aadhaar, Bank Details.",
        "application_process": "Apply via pmsvanidhi.mohua.gov.in or Mobile App; no collateral needed.",
        "official_website": "https://pmsvanidhi.mohua.gov.in/"
    },
    {
        "scheme_name": "Skill India Mission",
        "category": "Employment",
        "state": "National",
        "beneficiary": "Unskilled & Semi-skilled",
        "keywords": "skill mission, national skill dev, job ready training, vocational training",
        "short_description": "Umbrella program to coordinate all skill development efforts across India.",
        "objective": "To empower the youth of the country with skill sets which make them more employable and productive in their work environment.",
        "benefits": "Access to 40+ sectors and thousands of training centers; recognized NSDC certification.",
        "official_website": "https://www.skillindia.gov.in/"
    },
    {
        "scheme_name": "National Apprenticeship Promotion Scheme (NAPS)",
        "category": "Employment",
        "state": "National",
        "beneficiary": "Apprentices & Students",
        "keywords": "apprenticeship, industry training, skill development, naps govt fund",
        "short_description": "Promoting apprenticeship by sharing cost of stipend with employers.",
        "objective": "To promote apprenticeship training and to increase the engagement of apprentices by sharing the stipend cost.",
        "benefits": "Hands-on industry experience; 25% of prescribed stipend (up to ₹1500 per month) reimbursed by govt to the employer.",
        "eligibility": "Students who have completed ITI, Diploma, or Degree.",
        "application_process": "Register on the Apprenticeship portal (apprenticeshipindia.gov.in).",
        "official_website": "https://www.apprenticeshipindia.gov.in/"
    },
    {
        "scheme_name": "Atmanirbhar Bharat Rojgar Yojana",
        "category": "Employment",
        "state": "National",
        "beneficiary": "New Employees & Employers",
        "keywords": "pf subsidy, job creation incentive, abry, employment boost",
        "short_description": "Incentivizing employers for creation of new employment during recovery.",
        "objective": "To boost employment in the formal sector and incentivize creation of new employment opportunities.",
        "benefits": "Government pays the 12% employee share and 12% employer share of EPF for new employees for 2 years.",
        "eligibility": "Employees earning less than ₹15,000 per month in establishments registered with EPFO.",
        "official_website": "https://www.epfindia.gov.in/"
    },

    # --- FINANCE / PENSION / SAVINGS SCHEMES ---
    {
        "scheme_name": "PM Jan Dhan Yojana",
        "category": "Finance",
        "state": "National",
        "beneficiary": "Unbanked Citizens",
        "keywords": "zero balance account, bank for all, jan dhan, banking inclusion",
        "short_description": "Ensuring access to financial services (banking/savings/insurance) for all.",
        "objective": "To bring the unbanked population into the formal banking system.",
        "benefits": "Zero-balance account, RuPay debit card, ₹2 Lakh accidental insurance, ₹10,000 overdraft facility.",
        "eligibility": "Any Indian citizen above 10 years who doesn't have a bank account.",
        "documents_required": "Aadhaar Card (preferred), Voter ID, or other government ID.",
        "application_process": "Visit any bank branch or Bank Mitra center.",
        "faqs": "Q: Is there a minimum balance? A: No, it is a zero-balance account.",
        "helpline": "1800-11-0001",
        "official_website": "https://www.pmjdy.gov.in/"
    },
    {
        "scheme_name": "Atal Pension Yojana (APY)",
        "category": "Finance",
        "state": "National",
        "beneficiary": "Unorganized Sector Workers",
        "keywords": "guaranteed pension, old age security, apy, retirement fund",
        "short_description": "Pension scheme focusing on workers in the unorganized sector.",
        "objective": "To provide a social security net for the poor and underprivileged in the unorganized sector.",
        "benefits": "Guaranteed monthly pension of ₹1,000, ₹2,000, ₹3,000, ₹4,000 or ₹5,000 from age 60.",
        "eligibility": "Indian citizens aged 18-40 years with a bank account; should not be income tax payers.",
        "documents_required": "Aadhaar, Bank Account, Mobile Number.",
        "application_process": "Approach your bank branch where you have an account.",
        "important_dates": "Pension starts after reaching 60 years of age.",
        "official_website": "https://www.npscra.nsdl.co.in/scheme-details.php"
    },
    {
        "scheme_name": "PM Jeevan Jyoti Bima Yojana (PMJJBY)",
        "category": "Finance",
        "state": "National",
        "beneficiary": "All Bank Account Holders",
        "keywords": "life insurance, cheap bima, pmjjby, family protection",
        "short_description": "One-year life insurance scheme, renewable from year to year.",
        "objective": "To provide life insurance coverage at a very low cost to the masses.",
        "benefits": "₹2 Lakh life cover for death due to any reason.",
        "eligibility": "Citizens aged 18-50 years with a bank account.",
        "documents_required": "Auto-debit consent form, Aadhaar.",
        "application_process": "Enroll through your bank branch or internet banking.",
        "faqs": "Q: What is the premium? A: ₹436 per annum.",
        "official_website": "https://jansuraksha.gov.in/"
    },
    {
        "scheme_name": "PM Suraksha Bima Yojana (PMSBY)",
        "category": "Finance",
        "state": "National",
        "beneficiary": "All Bank Account Holders",
        "keywords": "accident insurance, pmsby, cheap medical insurance, injury cover",
        "short_description": "Accidental insurance scheme, renewable from year to year.",
        "objective": "To provide affordable accidental death and disability insurance to the common man.",
        "benefits": "₹2 Lakh for accidental death or total disability; ₹1 Lakh for partial disability.",
        "eligibility": "Citizens aged 18-70 years with a bank account.",
        "documents_required": "Auto-debit consent, Aadhaar.",
        "application_process": "Enroll through your bank branch.",
        "faqs": "Q: What is the annual premium? A: ₹20 per annum.",
        "official_website": "https://jansuraksha.gov.in/"
    },
    {
        "scheme_name": "Kisan Vikas Patra (KVP)",
        "category": "Finance",
        "state": "National",
        "beneficiary": "All Citizens",
        "keywords": "money double, long term saving, kvp, safe investment",
        "short_description": "Post office savings scheme that doubles your money in fixed period.",
        "objective": "To promote long-term savings among citizens through a secure government instrument.",
        "benefits": "Money doubles in 115 months (approx 9.5 years); fully safe; can be used as collateral.",
        "eligibility": "Any Indian adult citizen; joint accounts also allowed.",
        "application_process": "Available at all Post Offices.",
        "official_website": "https://www.nsiindia.gov.in/"
    },
    {
        "scheme_name": "Public Provident Fund (PPF)",
        "category": "Finance",
        "state": "National",
        "beneficiary": "All Citizens",
        "keywords": "tax saving, ppf, retirement fund, long term deposit",
        "short_description": "Popular long-term savings-cum-tax-saving instrument.",
        "objective": "To mobilize small savings by offering an investment with reasonable returns and tax benefits.",
        "benefits": "Risk-free returns (7.1%), tax-free interest, and deduction under Section 80C.",
        "eligibility": "Any Indian citizen can open a PPF account.",
        "documents_required": "Aadhaar, PAN, Photo, Nomination form.",
        "application_process": "Open at Post Offices or major public/private banks.",
        "official_website": "https://www.nsiindia.gov.in/"
    },
    {
        "scheme_name": "National Savings Certificate (NSC)",
        "category": "Finance",
        "state": "National",
        "beneficiary": "Individuals",
        "keywords": "nsc, tax saver bond, fixed deposit govt, safe saving",
        "short_description": "Fixed income savings scheme for mid-income investors.",
        "objective": "To encourage small savings and provide a tax-advantaged safe investment option.",
        "benefits": "7.7% interest rate; 5-year lock-in; tax deduction under Section 80C.",
        "eligibility": "Indian residents (NRIs excluded).",
        "application_process": "Purchase at any Post Office.",
        "official_website": "https://www.nsiindia.gov.in/"
    },
    {
        "scheme_name": "PM Shram Yogi Maandhan (PM-SYM)",
        "category": "Finance",
        "state": "National",
        "beneficiary": "Unorganized Workers",
        "keywords": "pension for workers, rickshaw puller pension, domestic worker fund, pm-sym",
        "short_description": "Social security pension for unorganized sector workers.",
        "objective": "To provide old age protection to unorganized workers who earn less than ₹15,000 per month.",
        "benefits": "Guaranteed ₹3,000 monthly pension after attaining age 60.",
        "eligibility": "Unorganized workers aged 18-40 years; monthly income <= ₹15,000.",
        "documents_required": "Aadhaar, Bank Account (Jan Dhan preferred).",
        "application_process": "Register at any Common Service Centre (CSC).",
        "official_website": "https://maandhan.in/"
    }
]

def update_batch_4():
    if not os.path.exists(JSON_PATH):
        return
    
    with open(JSON_PATH, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    data["schemes"].extend(BATCH_4)
    
    with open(JSON_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)
        
    df_new = pd.DataFrame(BATCH_4)
    search_cols = ['scheme_name', 'category', 'state', 'beneficiary', 'keywords', 'short_description']
    df_new[search_cols].to_csv(CSV_PATH, mode='a', header=False, index=False)
    
    print(f"Batch 4 integrated: {len(BATCH_4)} schemes added.")

if __name__ == "__main__":
    update_batch_4()
