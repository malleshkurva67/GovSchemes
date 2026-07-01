# Multilingual NLP Package for Indian Languages
from .language_detector import identify_language
from .translator import translate_to_english, translate_from_english
from .preprocess import preprocess_query, normalize_response
from .gemini_handler import generate_multilingual_response
