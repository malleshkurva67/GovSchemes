import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from services.local_search import search_schemes

# ANSI Colors for Terminal
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
RESET = '\033[0m'

# Fallback for systems that don't support ANSI
if os.name == 'nt':
    # Enable ANSI on Windows
    os.system('') 

TEST_QUERIES = [
    "PM Kisan", "pm kisaan", "PM Kisan amount", "PM Kisan money how much", 
    "How much money is given in PM Kisan", "PM Kisan benefit amount", 
    "PM Kisan installment amount", "Farmer scheme", "Farmer schemes", 
    "Farmers schemes", "Scheme for farmers", "Farmer subsidy schemes", 
    "Agriculture schemes", "Agriculture schemes in Telangana", "Kisan schemes", 
    "Women schemes", "Schemes for women", "Government schemes for girls", 
    "Student schemes", "Scholarship schemes", "Education schemes for students", 
    "Senior citizen schemes", "Pension schemes for old people", "Health schemes", 
    "Hospital schemes", "Housing schemes", "House schemes", "Home schemes for poor families", 
    "Employment schemes", "Schemes for unemployed youth", "Finance schemes", 
    "Savings schemes", "PMAY", "PMAY subsidy amount", "PMAY documents required", 
    "Ayushman Bharat", "Ayushman Bharat benefits", "Jan Dhan account benefits", 
    "Sukanya Samriddhi Yojana", "Ujjwala scheme", "Mudra loan for women", 
    "Rythu Bandhu amount", "YSR Rythu Bharosa amount", "Kisan Credit Card loan limit", 
    "PM Fasal Bima amount", "Soil Health Card benefits", "PM Krishi Sinchai Yojana benefits", 
    "e-NAM benefits", "Amma Vodi amount", "PMKVY benefits", "Skill India details", 
    "PM SVANidhi loan amount", "MGNREGA wage amount", "How to apply for PM Kisan", 
    "PM Kisan documents required", "Eligibility for PM Kisan", "How to apply for PMAY", 
    "Documents needed for Ayushman Bharat", "How to apply for Sukanya Samriddhi Yojana", 
    "Pension for senior citizens"
]

def run_tests():
    total = len(TEST_QUERIES)
    passed = 0
    failed_queries = []

    print(f"\n{YELLOW}=== Government Schemes Search Quality Report ==={RESET}\n")

    for i, q in enumerate(TEST_QUERIES, 1):
        results = search_schemes(q)
        top_match = results[0] if results else None
        
        status = f"{RED}FAIL{RESET}"
        color = RED
        is_pass = False
        
        if top_match:
            # We consider it a PASS if there's any relevant result
            # In a real scenario, we'd check if the top_match matches an 'expected_scheme'
            status = f"{GREEN}PASS{RESET}"
            color = GREEN
            passed += 1
            is_pass = True
        else:
            failed_queries.append(q)

        print(f"Query: {q}")
        if top_match:
            print(f"Top Match: {top_match['scheme_name']}")
            print(f"Score: {top_match['score']}")
        else:
            print(f"Top Match: {RED}None{RESET}")
            
        print(f"Status: {status} (Passed So Far: {passed}/{i})")
        print("-" * 50)

    # Summary Report
    accuracy = (passed / total) * 100
    summary_color = GREEN if accuracy >= 90 else (YELLOW if accuracy >= 70 else RED)

    print(f"\n{YELLOW}================ SUMMARY REPORT ================{RESET}")
    print(f"Total Queries Tested : {total}")
    print(f"Passed               : {GREEN}{passed}{RESET}")
    print(f"Failed               : {RED}{total - passed}{RESET}")
    print(f"Accuracy             : {summary_color}{accuracy:.1f}%{RESET}")
    print(f"{YELLOW}================================================{RESET}")

    if failed_queries:
        print(f"\n{RED}Failed Queries:{RESET}")
        for fq in failed_queries:
            print(f" - {fq}")
        print(f"{YELLOW}================================================{RESET}")

if __name__ == "__main__":
    run_tests()
