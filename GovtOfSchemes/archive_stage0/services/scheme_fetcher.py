from services.nlp_service import nlp_service
from services.rag_service import rag_manager
from services.hybrid_search_service import hybrid_search_service
from services.cache_service import get_cached_result, save_to_cache

# Multilingual Imports
from multilingual.language_detector import identify_language
from multilingual.translator import translate_to_english, translate_from_english, translate_scheme
from multilingual.preprocess import preprocess_query, normalize_response

def fetch_schemes(query, context=None, target_lang=None):
    """
    Main logic to fetch schemes with MULTILINGUAL support:
    1. Preprocess & Language Detection
    2. Translate to English
    3. AI-powered intent & entity extraction (Gemini)
    4. Tiered Search (Internal -> Hybrid -> External)
    5. Back-translate the final response
    """
    
    # 1. Preprocess & Language Detection
    query = preprocess_query(query)
    
    if target_lang:
        source_lang = target_lang
    else:
        source_lang, conf = identify_language(query)
    
    # 2. Translate to English for internal processing
    english_query = translate_to_english(query, source_lang)
    
    # 3. AI-powered intent extraction
    nlp_data = nlp_service.extract_intent_and_entities(english_query)
    intent = nlp_data.get("intent", "search")
    
    # 4. Handle Follow-up Intents (using existing context logic but with better intent detection)
    if intent != "search" and context and context.get("last_scheme"):
        last_scheme = context["last_scheme"]
        
        # Special case for full_details
        if intent == "full_details":
            msg = translate_from_english(f"Opening full details for **{last_scheme['scheme_name']}**...", source_lang)
            translated_scheme = translate_scheme(last_scheme, source_lang)
            return {
                "results": [translated_scheme],
                "message": msg,
                "context": {"last_scheme": translated_scheme},
                "trigger_detail_view": True
            }
        
        field_map = {
            "details": "short_description", "eligibility": "eligibility",
            "documents": "documents_required", "benefits": "benefits",
            "process": "application_process", "faqs": "faqs"
        }
        field = field_map.get(intent, "short_description")
        info = last_scheme.get(field, "I don't have that specific information yet.")
        
        msg = f"Regarding **{last_scheme['scheme_name']}**, here are the {intent}: \n\n{info}"
        translated_msg = translate_from_english(msg, source_lang)
        translated_scheme = translate_scheme(last_scheme, source_lang)
        
        return {
            "results": [translated_scheme],
            "message": normalize_response(translated_msg),
            "context": {"last_scheme": translated_scheme}
        }

    # 5. Check Cache (only for direct searches)
    if intent in ["search", "scheme_details"]:
        cached_results = get_cached_result(english_query)
        if cached_results:
            translated_results = [translate_scheme(s, source_lang) for s in cached_results]
            # Form a direct list response instead of a prefix
            msg = "Here are the details from our records:"
            return {
                "results": translated_results,
                "message": translate_from_english(msg, source_lang),
                "context": {"last_scheme": translated_results[0] if translated_results else None}
            }
        
    # 6. Hybrid Vector Search + Web Fallback (Orchestrated by Hybrid Service)
    hybrid_response = hybrid_search_service.perform_search(english_query, nlp_data=nlp_data)
    results = hybrid_response.get("results", [])
    label = hybrid_response.get("label", "Hybrid Answer")
    sources = hybrid_response.get("sources", [])
    msg = hybrid_response.get("message", "I found some information for you.")
    
    # 7. Save results to cache (Internal verified only)
    if results and label == "Verified Scheme":
        save_to_cache(english_query, results)
        
    # 8. Final Message Construction & Back-translation
    translated_msg = translate_from_english(msg, source_lang)
    
    # 9. Translate all results if in multilingual mode
    if source_lang != 'en' and results:
        results = [translate_scheme(s, source_lang) for s in results]
        
    return {
        "results": results,
        "message": normalize_response(translated_msg),
        "label": label,
        "sources": sources,
        "context": {"last_scheme": results[0] if results else None},
        "detected_lang": source_lang 
    }

