import pandas as pd
import json
import os
import difflib

CSV_PATH = os.path.join("database", "schemes_master.csv")
JSON_PATH = os.path.join("database", "cached_schemes.json")

# Multi-mapping synonym dictionary
SYNONYMS = {
    # Farmers / Ag
    "farmer": ["farmers", "agriculture", "kisan", "agri", "farming", "rythu", "cultivator"],
    "farmers": ["farmer", "agriculture", "kisan", "rythu"],
    "agriculture": ["farmer", "kisan", "agri", "rythu"],
    "kisan": ["farmer", "agriculture", "farmers"],
    "rythu": ["farmer", "agriculture", "kisan"],
    
    # Schemes / Metadata
    "scheme": ["schemes", "yojana", "program", "policy", "benefit"],
    "schemes": ["scheme", "yojana", "benefits"],
    "yojana": ["scheme", "schemes"],
    
    # Women / Girls
    "women": ["woman", "female", "girl", "girls", "mahila", "lady", "ladies"],
    "woman": ["women", "female", "girl", "mahila"],
    "female": ["women", "woman", "girl", "mahila"],
    "girl": ["women", "female", "girls", "daughter"],
    
    # Students / Education
    "student": ["students", "scholarship", "education", "study", "college", "school"],
    "students": ["student", "scholarship", "education"],
    "scholarship": ["student", "education", "stipend"],
    "education": ["student", "scholarship", "learning"],
    
    # Seniors
    "senior": ["old age", "pension", "elderly", "citizen", "retired"],
    "pension": ["senior", "retirement", "old age", "monthly amount"],
    
    # Housing
    "house": ["housing", "home", "awas", "construction", "building", "dwelling"],
    "housing": ["house", "home", "awas"],
    "home": ["house", "housing", "awas"],
    
    # Health
    "health": ["hospital", "treatment", "medical", "insurance", "doctor", "bima"],
    "hospital": ["health", "treatment", "medical"],
    
    # Money / Amount
    "money": ["amount", "benefit", "cash", "subsidy", "finance", "payment", "installment"],
    "amount": ["money", "benefit", "cash", "payment"],
    "benefit": ["money", "amount", "profit", "help"],
    
    # Application terms
    "apply": ["registration", "enrollment", "process", "register"],
    "registration": ["apply", "enrollment", "sign up"],
}

STOP_WORDS = {"how", "to", "for", "the", "in", "of", "and", "is", "about", "with"}

def load_data():
    if not os.path.exists(CSV_PATH):
        return pd.DataFrame()
    return pd.read_csv(CSV_PATH)

def normalize_text(text):
    """Clean text and handle common plurals/suffixes"""
    text = str(text).lower().strip()
    # Simple plural handling
    if text.endswith('s') and len(text) > 3:
        # Check if it's 'ies' -> 'y'
        if text.endswith('ies'):
            return text[:-3] + 'y'
        return text[:-1]
    return text

def get_tokens(text):
    """Split text into normalized tokens, filtering stop words"""
    words = str(text).lower().replace(',', ' ').replace('(', ' ').replace(')', ' ').split()
    return [normalize_text(w) for w in words if normalize_text(w) not in STOP_WORDS]

def get_synonyms(token):
    """Get all synonyms for a token"""
    syns = [token]
    for key, values in SYNONYMS.items():
        if token == key:
            syns.extend(values)
        elif token in values:
            syns.append(key)
    return list(set(syns))

def is_fuzzy_match(word1, word2, threshold=0.85):
    """Check if two words are typos of each other"""
    return difflib.SequenceMatcher(None, word1, word2).ratio() >= threshold

def search_schemes(query):
    df = load_data()
    if df.empty:
        return []

    query_tokens = get_tokens(query)
    if not query_tokens:
        return []

    results = []

    for _, row in df.iterrows():
        score = 0
        match_details = {"direct": 0, "synonym": 0, "fuzzy": 0}
        
        # Extract metadata
        fields = {
            "name": (str(row.get('scheme_name', '')), 100),
            "keywords": (str(row.get('keywords', '')), 80),
            "beneficiary": (str(row.get('beneficiary', '')), 60),
            "category": (str(row.get('category', '')), 50),
            "description": (str(row.get('short_description', '')), 20)
        }

        # Analyze each field against each query token
        for field_name, (field_val, field_weight) in fields.items():
            field_tokens = get_tokens(field_val)
            
            for q_token in query_tokens:
                token_matched = False
                
                # 1. Direct or Partial Token Match (High weight)
                for f_token in field_tokens:
                    if q_token == f_token:
                        score += field_weight
                        match_details["direct"] += 1
                        token_matched = True
                        break
                    elif q_token in f_token:
                        score += field_weight * 0.7
                        token_matched = True
                        break
                
                if token_matched: continue

                # 2. Synonym Matching (Medium weight)
                q_syns = get_synonyms(q_token)
                for syn in q_syns:
                    if any(syn == f_token for f_token in field_tokens):
                        score += field_weight * 0.6
                        match_details["synonym"] += 1
                        token_matched = True
                        break
                
                if token_matched: continue

                # 3. Fuzzy Matching / Typo Tolerance (Low weight)
                for f_token in field_tokens:
                    if is_fuzzy_match(q_token, f_token):
                        score += field_weight * 0.5
                        match_details["fuzzy"] += 1
                        token_matched = True
                        break

        # 4. Entire query in name (Bonus for accuracy)
        clean_query = " ".join(query_tokens)
        if clean_query in str(row.get('scheme_name', '')).lower():
            score += 50

        if score > 0:
            results.append({
                "scheme_name": row.get('scheme_name'),
                "category": row.get('category'),
                "state": row.get('state'),
                "beneficiary": row.get('beneficiary'),
                "short_description": row.get('short_description'),
                "score": score
            })

    # Deduplicate and sort
    results.sort(key=lambda x: x['score'], reverse=True)
    return results

def get_full_details(scheme_name):
    if not os.path.exists(JSON_PATH): return None
    try:
        with open(JSON_PATH, 'r', encoding='utf-8') as f:
            data = json.load(f)
        if isinstance(data, dict) and "schemes" in data:
            for scheme in data["schemes"]:
                if scheme.get('scheme_name') == scheme_name: return scheme
        elif isinstance(data, dict):
            for key in data:
                for scheme in data[key]:
                    if scheme.get('scheme_name') == scheme_name: return scheme
    except Exception as e:
        print(f"Error: {e}")
    return None

if __name__ == "__main__":
    # Test typo tolerance
    results = search_schemes("pm kisaan")
    print(f"Results for 'pm kisaan' (typo): {len(results)}")
    if results: print(f"Top result: {results[0]['scheme_name']}")
    
    # Test plural/synonym
    results = search_schemes("farmers schemes")
    print(f"\nResults for 'farmers schemes': {len(results)}")
    if results: print(f"Top result: {results[0]['scheme_name']}")
