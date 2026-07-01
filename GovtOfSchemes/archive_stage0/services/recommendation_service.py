import sqlite3
import os
import json
from services.auth_service import get_db_connection
from services.rag_service import rag_manager
from services.hybrid_search_service import hybrid_search_service
from services.profile_service import get_full_profile

def get_recommendations(user_id, lang='en'):
    """
    Hybrid Recommendation Logic:
    1. Extract key attributes from user profile (Occupation, State, Disability, etc.)
    2. Construct a search query based on these attributes.
    3. Perform a hybrid search to find the most relevant schemes.
    4. Apply a secondary LLM filter/ranking if needed.
    """
    profile_data = get_full_profile(user_id)
    eligibility = profile_data['eligibility']
    # Construct descriptive query for RAG
    # Example: "Schemes for a student in Telangana with low income"
    traits = []
    if eligibility.get('is_farmer'): traits.append("farmer")
    if eligibility.get('is_student'): traits.append("student")
    if eligibility.get('is_working_woman'): traits.append("working woman")
    if eligibility.get('is_senior_citizen'): traits.append("senior citizen")
    if eligibility.get('disability_status'): traits.append("person with disability")
    
    occupation = eligibility.get('occupation')
    if occupation and occupation.lower() != 'none':
        traits.append(occupation)
        
    state = profile_data['profile'].get('state', 'India')
    
    query_parts = ["schemes for"]
    if traits:
        query_parts.append(", ".join(traits))
    query_parts.append(f"in {state}")
    
    search_query = " ".join(query_parts)
    
    # Use existing hybrid search service
    response = hybrid_search_service.perform_search(search_query)
    results = response.get("results", [])
    
    # In a real app, we might check eligibility for ALL results to get the count.
    # For now, we'll use the search result count as the 'eligible' count for the demo.
    eligible_count = len(results)
    
    return {
        "results": results[:5],
        "eligible_schemes_count": eligible_count
    }

def check_scheme_eligibility(user_id, scheme_id, extra_answers=None):
    """
    Check if a specific user is eligible for a specific scheme.
    Directly uses Gemini API with scheme name, description, and user profile.
    """
    profile_data = get_full_profile(user_id)
    
    # Get scheme metadata from RAG
    scheme_name = scheme_id
    scheme_description = ""
    for meta in rag_manager.metadata:
        if meta.get('scheme_name') == scheme_id or meta.get('id') == scheme_id:
            scheme_name = meta.get('scheme_name')
            # Build a richer description for Gemini
            scheme_description = f"Objective: {meta.get('objective', '')}. Details: {meta.get('short_description', '')}. Eligibility: {meta.get('eligibility', 'Check website')}"
            break
            
    if not scheme_description:
        return {"eligibility_status": "Missing Information", "reason": "Scheme details not found."}

    # Format user profile for prompt
    user_p = {
        "Personal": profile_data.get('profile', {}),
        "Eligibility Flags": profile_data.get('eligibility', {}),
        "Conditional Details": profile_data.get('conditionals', {})
    }

    prompt = f"""
You are an eligibility checker for Indian government schemes.

Scheme Name:
{scheme_name}

Scheme Description:
{scheme_description}

User Profile:
{json.dumps(user_p, indent=2)}

Additional User Answers:
{json.dumps(extra_answers or {}, indent=2)}

Determine whether the user is:
- Eligible
- Not Eligible
- Partially Eligible
- Missing Information

Return JSON with:
- eligibility_status
- reason
- missing_information (list)
- required_documents (list)
- next_steps (list)
- alternative_schemes (list)
"""

    from multilingual.gemini_handler import model
    try:
        response = model.generate_content(prompt)
        text = response.text
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0].strip()
        elif "{" in text:
            text = text[text.find("{"):text.rfind("}")+1]
            
        return json.loads(text)
    except Exception as e:
        return {
            "eligibility_status": "Missing Information", 
            "reason": f"AI verification error: {str(e)}",
            "missing_information": [],
            "required_documents": [],
            "next_steps": ["Try checking official website"],
            "alternative_schemes": []
        }
