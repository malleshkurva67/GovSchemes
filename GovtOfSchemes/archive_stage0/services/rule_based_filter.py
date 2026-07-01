import re

CATEGORY_KEYWORDS = {
    "Agriculture": ["farmer", "kisan", "crop", "agriculture", "fertilizer", "soil", "harvest", "rythu"],
    "Women": ["women", "girl", "female", "bride", "marriage", "mother", "maternal", "lady", "shakti"],
    "Health": ["health", "hospital", "insurance", "medical", "ayushman", "doctor", "medicine", "treatment"],
    "Education": ["student", "school", "scholarship", "education", "college", "university", "learning", "study"],
    "Housing": ["house", "home", "housing", "pmax", "urban", "rural", "construction"],
    "Finance": ["bank", "money", "banking", "finance", "loan", "credit", "saving", "pension", "account"]
}

STATE_KEYWORDS = {
    "Telangana": ["telangana", "hyderabad", "ts"],
    "Andhra Pradesh": ["andhra", "ap", "vijayawada", "amaravati", "andhra pradesh"],
    "National": ["india", "national", "central", "bharat", "pm", "pradhan mantri"]
}

BENEFICIARY_KEYWORDS = {
    "Farmers": ["farmer", "kisan", "cultivator", "rythu"],
    "Women": ["women", "girls", "female", "lady", "mother"],
    "Students": ["student", "child", "children", "youth", "minor"],
    "General": ["poor", "low income", "vulnerable", "family", "households", "citizen"]
}

FOLLOW_UP_INTENTS = {
    "full_details": ["full details", "complete info", "everything about", "all about", "deep dive", "detailed view"],
    "details": ["more", "details", "explain", "describe", "about", "tell me more", "how does it work"],
    "eligibility": ["eligible", "who can apply", "eligibility", "qualification", "can i get", "am i eligible"],
    "documents": ["documents", "docs", "paperwork", "id proof", "required files", "what do i need"],
    "process": ["process", "apply", "how to apply", "registration", "steps", "application"],
    "faqs": ["faq", "questions", "common", "help", "answers"]
}

def extract_keywords(query, context=None):
    """
    Extracts category, state, and beneficiary from a query string.
    Supports contextual follow-up detection.
    """
    query = query.lower()
    
    extracted = {
        "category": None,
        "state": None,
        "beneficiary": None,
        "intent": "search", # default intent
        "keywords": []
    }
    
    # Check for follow-up intents first if context exists
    if context and context.get("last_scheme"):
        for intent, keywords_list in FOLLOW_UP_INTENTS.items():
            if any(re.search(r'\b' + re.escape(k) + r'\b', query) for k in keywords_list):
                extracted["intent"] = intent
                break
    
    # Extract Category
    for cat, keywords_list in CATEGORY_KEYWORDS.items():
        if any(re.search(r'\b' + re.escape(k) + r'\b', query) for k in keywords_list):
            extracted["category"] = cat
            break
            
    # Extract State
    for state, keywords_list in STATE_KEYWORDS.items():
        if any(re.search(r'\b' + re.escape(k) + r'\b', query) for k in keywords_list):
            extracted["state"] = state
            break
            
    # Extract Beneficiary
    for beneficiary, keywords_list in BENEFICIARY_KEYWORDS.items():
        if any(re.search(r'\b' + re.escape(k) + r'\b', query) for k in keywords_list):
            extracted["beneficiary"] = beneficiary
            break
            
    # Fallback to general tokens as keywords
    extracted["keywords"] = [token for token in query.split() if len(token) > 3]
    
    return extracted
