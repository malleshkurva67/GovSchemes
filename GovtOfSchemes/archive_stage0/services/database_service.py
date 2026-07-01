import pandas as pd
import os

CSV_PATH = os.path.join("database", "schemes_master.csv")

def search_local_schemes(entities):
    """
    Search for schemes in the local CSV file based on extracted entities.
    """
    if not os.path.exists(CSV_PATH):
        return []
    
    df = pd.read_csv(CSV_PATH)
    
    # Initialize mask as all True
    mask = pd.Series([True] * len(df))
    
    # Filter by category if found
    if entities.get("category"):
        mask &= (df["category"].str.contains(entities["category"], case=False, na=False))
        
    # Filter by state if found, but always include "National" for state queries
    if entities.get("state"):
        if entities["state"] != "National":
            mask &= (df["state"].str.contains(f"({entities['state']}|National)", case=False, na=False, regex=True))
        else:
            mask &= (df["state"].str.contains("National", case=False, na=False))
            
    # Filter by beneficiary if found
    if entities.get("beneficiary"):
        mask &= (df["beneficiary"].str.contains(entities["beneficiary"], case=False, na=False))
        
    # If no results found, try a keyword match
    results = df[mask].to_dict(orient="records")
    
    if not results and entities.get("keywords"):
        # Try keyword matching on tags/description
        keyword_mask = pd.Series([False] * len(df))
        for kw in entities["keywords"]:
            keyword_mask |= (df["keywords"].str.contains(kw, case=False, na=False))
            keyword_mask |= (df["scheme_name"].str.contains(kw, case=False, na=False))
            
        results = df[keyword_mask].to_dict(orient="records")
        
    return results
