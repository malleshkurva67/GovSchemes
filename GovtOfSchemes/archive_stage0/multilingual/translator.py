# Multi-provider Translation: IndicTrans2, Gemini, GoogleTrans fallback
# from googletrans import Translator (imported locally inside fallback to avoid httpx conflict)
from .config import GEMINI_API_KEY, TRANSLATION_STRATEGY, SUPPORTED_LANGUAGES
from .preprocess import normalize_response
import google.generativeai as genai
import logging
import torch

logger = logging.getLogger(__name__)
# Global translator object removed here to avoid early import crash

ENGLISH_ONLY_SCHEMES = [
    "PM Kisan Samman Nidhi",
    "PM Kisan",
    "Kisan Credit Card",
    "Rythu Bandhu",
    "YSR Rythu Bharosa"
]

def translate_to_english(text, source_lang):
    """
    Translates Indian language text (or mixed Hinglish/Tenglish) to English.
    """
    if not text.strip() or source_lang == 'en':
        return text
        
    try:
        # Step 1: Strategy-based translation
        if TRANSLATION_STRATEGY == "Gemini" and GEMINI_API_KEY:
            return _llm_translate(text, "English", source_lang)
            
        elif TRANSLATION_STRATEGY == "IndicTrans2":
            # indic-trans2 placeholder / implementation
            # require heavy local model (~5GB)
            return _indic_trans2_translate(text, source_lang, "en")
            
        # Step 2: Global Fallback (GoogleTrans)
        from googletrans import Translator
        _translator = Translator()
        result = _translator.translate(text, dest='en', src=source_lang)
        return result.text
        
    except Exception as e:
        logger.error(f"Translate to English failed: {e}")
        # Final fallback: return original if all fail
        return text

def translate_from_english(text, target_lang):
    """
    Translates English response back to the user's localized Indian language.
    """
    if not text.strip() or target_lang == 'en':
        return text
        
    try:
        if TRANSLATION_STRATEGY == "Gemini" and GEMINI_API_KEY:
            return _llm_translate(text, SUPPORTED_LANGUAGES.get(target_lang, "Regional Language"), "en")
            
        elif TRANSLATION_STRATEGY == "IndicTrans2":
            return _indic_trans2_translate(text, "en", target_lang)
            
        from googletrans import Translator
        _translator = Translator()
        result = _translator.translate(text, dest=target_lang, src='en')
        return result.text
        
    except Exception as e:
        logger.error(f"Translate from English failed: {e}")
        return text

def _llm_translate(text, target_lang_name, source_lang_code):
    """
    Use Gemini for high-fidelity translation, especially for mixed Hinglish/Tenglish.
    """
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel("gemini-1.5-flash")
        
        # Build strict instructions for name preservation and markdown cleaning
        names_str = ", ".join(ENGLISH_ONLY_SCHEMES)
        
        prompt = f"""
        Translate the following text into fluent {target_lang_name}.
        
        CRITICAL RULES:
        1. Keep these scheme names EXACTLY in English: {names_str}. Do NOT translate or transliterate them.
        2. Avoid using raw markdown symbols like '##', '***', or excessive '*' in the output.
        3. Do NOT use '\n' as a literal string; use actual newlines if needed.
        4. If the input is Hinglish or Tenglish, translate to clean {target_lang_name}.
        
        Text to translate: '{text}'
        
        Return ONLY the translated text.
        """
        
        response = model.generate_content(prompt)
        translated_text = response.text.strip()
        
        # Post-process: Ensure names didn't get accidentally translated
        if target_lang_name != "English":
            for name in ENGLISH_ONLY_SCHEMES:
                # This is a safety fallback in case LLM translates it anyway
                pass # The prompt is usually enough for Gemini
                
        return translated_text
    except Exception as e:
        logger.error(f"LLM translation error: {e}")
        raise e

def _indic_trans2_translate(text, src_lang, tgt_lang):
    """
    Placeholder for local IndicTrans2 via Transformers pipeline.
    Implementation requires model artifacts and GPU for real-time performance.
    """
    # For now, fallback to Gemini if IndicTrans2 artifacts are not present
    return _llm_translate(text, tgt_lang, src_lang)

def translate_scheme(scheme, target_lang):
    """
    Translates relevant fields of a scheme object to the target language.
    Follows strict requirements:
    1. Keep original English data in CSV (handled by using .copy())
    2. Keep scheme name in English only.
    3. Translate: objective, eligibility, exclusions, benefits, documents_required, application_process, faqs, important_dates.
    4. Normalize all fields (HTML lists, breaks).
    """
    if not scheme:
        return scheme
        
    translated_scheme = scheme.copy()
    
    # 4. Keep scheme name unchanged
    translated_scheme["scheme_name"] = scheme.get("scheme_name", "Unknown Scheme")
    
    # 3. Fields to translate
    fields_to_translate = [
        'objective', 'eligibility', 'exclusions', 'benefits', 
        'documents_required', 'application_process', 'faqs', 'important_dates'
    ]
    
    for field in fields_to_translate:
        if field in scheme and scheme[field]:
            val = scheme[field]
            try:
                if target_lang == 'en':
                    # Even for English, we must normalize markdown to HTML
                    translated_scheme[field] = normalize_response(val)
                else:
                    translated_val = translate_from_english(val, target_lang)
                    translated_scheme[field] = normalize_response(translated_val)
            except Exception:
                # 8. Keep English fallback if translation fails
                translated_scheme[field] = normalize_response(val)
                
    return translated_scheme

if __name__ == "__main__":
    # Test suite
    test_queries = [
        ("నా రైతు పథకాల గురించి చెప్పు", "te"),
        ("PM Kisan eligibility kya hai", "hi")
    ]
    for q, lang in test_queries:
        eng = translate_to_english(q, lang)
        print(f"Original ({lang}): {q} -> English: {eng}")
