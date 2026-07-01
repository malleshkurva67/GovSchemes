# Language identification with LLM fallback for Hinglish/Tenglish/Mixed
from langdetect import detect, detect_langs, DetectorFactory
from .config import SUPPORTED_LANGUAGES, MIN_CONFIDENCE, GEMINI_API_KEY
import google.generativeai as genai
import logging

# Standardize results
DetectorFactory.seed = 0
logger = logging.getLogger(__name__)

def identify_language(text):
    """
    Detects the language of the input text using langdetect with LLM fallback.
    Returns: iso_code (str), confidence (float)
    """
    if not text.strip():
        return 'en', 1.0
        
    try:
        # Step 1: Classical Detection (langdetect)
        langs = detect_langs(text)
        top_lang = langs[0]
        
        # If confidence is high and language is supported
        if top_lang.lang in SUPPORTED_LANGUAGES and top_lang.prob > MIN_CONFIDENCE:
            return top_lang.lang, top_lang.prob
            
        # Step 2: Advanced Detection for Mixed/Regional Languages (Gemini Fallback)
        if GEMINI_API_KEY:
            return _llm_detect(text)
            
        # Default to top lang if no LLM key
        return top_lang.lang, top_lang.prob
        
    except Exception as e:
        logger.error(f"Language detection error: {e}")
        return 'en', 1.0

def _llm_detect(text):
    """
    Use Gemini for precise language detection of mixed/low-resource text.
    """
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel("gemini-1.5-flash")
        
        prompt = f"""
        Analyze the following text and identify its primary Indian language code (ISO 639-1).
        If the text is mixed like Hinglish (Hindi+English) or Tenglish (Telugu+English), 
        return the code of the regional language ('hi' for Hinglish, 'te' for Tenglish).
        Return ONLY the two-letter language code.
        Text: '{text}'
        """
        
        response = model.generate_content(prompt)
        code = response.text.strip().lower()
        
        # Validation
        if code[:2] in SUPPORTED_LANGUAGES:
            return code[:2], 0.95
            
        return 'en', 0.8
        
    except Exception as e:
        logger.error(f"LLM detection error: {e}")
        return 'en', 1.0

if __name__ == "__main__":
    # Test suite
    test_queries = [
        "నా రైతు పథకాల గురించి చెప్పు",       # Telugu
        "PM Kisan eligibility kya hai",       # Hinglish (Hindi)
        "Tamil Nadu government education",    # English
        "Tamilil Sollunga"                   # Tamil (transliterated)
    ]
    for q in test_queries:
        lang, conf = identify_language(q)
        print(f"Query: {q} | Detected: {lang} ({conf:.2f})")
