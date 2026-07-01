# Unified Configuration for Multilingual NLP pipeline
import os
from dotenv import load_dotenv

load_dotenv()

# Supported Indian Languages (ISO 639-1)
SUPPORTED_LANGUAGES = {
    'hi': 'Hindi',
    'te': 'Telugu',
    'ta': 'Tamil',
    'kn': 'Kannada',
    'ml': 'Malayalam',
    'mr': 'Marathi',
    'bn': 'Bengali',
    'gu': 'Gujarati',
    'pa': 'Punjabi',
    'ur': 'Urdu',
    'en': 'English'
}

# Translation Strategies: 'IndicTrans2', 'Gemini', 'GoogleTrans'
TRANSLATION_STRATEGY = os.getenv("TRANSLATION_STRATEGY", "Gemini")

# Speech Strategies: 'Whisper', 'gTTS', 'Disabled'
STT_MODE = os.getenv("STT_MODE", "whisper")
WHISPER_MODEL = os.getenv("WHISPER_MODEL", "base")
TTS_STRATEGY = os.getenv("TTS_STRATEGY", "gTTS")

# Model Paths & Keys
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
INDIC_TRANS_MODEL_PATH = "models/indictrans2" # Optional for local heavy usage

# Confidence Thresholds
MIN_CONFIDENCE = 0.5
FALLBACK_TO_GEMINI = True

# UI Translation Map (Static Strings)
# This will be used by ui_translator.py to localize the interface.
UI_STRINGS = {
    'welcome': {
        'en': 'Welcome to Hyperlocal Navigator',
        'hi': 'हाइपरलोकल नेविगेटर में आपका स्वागत है',
        'te': 'హైపర్‌లోకల్ నావిగేటర్‌కు స్వాగతం',
        'ta': 'ஹைப்பர்லோக்கல் நேவிகேட்டருக்கு வரவேற்கிறோம்'
    },
    'search_placeholder': {
        'en': 'Ask anything about government schemes...',
        'hi': 'सरकारी योजनाओं के बारे में कुछ भी पूछें...',
        'te': 'ప్రభుత్వ పథకాల గురించి ఏదైనా అడగండి...',
        'ta': 'அரசு திட்டங்கள் பற்றி எதையும் கேளுங்கள்...'
    }
}

# Folder for temporary audio files
TEMP_AUDIO_DIR = "temp_audio"
if not os.path.exists(TEMP_AUDIO_DIR):
    os.makedirs(TEMP_AUDIO_DIR)
