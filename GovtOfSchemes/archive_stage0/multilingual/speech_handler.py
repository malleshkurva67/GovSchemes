# Speech-to-Text and Text-to-Speech Handler
import os
import base64
from io import BytesIO
from gtts import gTTS
from pydub import AudioSegment
from .config import TEMP_AUDIO_DIR, STT_MODE

def get_tts_audio_base64(text, lang='en'):
    """
    Generates TTS audio and returns it as a Base64 string for direct playback.
    """
    try:
        if not text.strip():
            return None
            
        tts = gTTS(text=text, lang=lang)
        fp = BytesIO()
        tts.write_to_fp(fp)
        fp.seek(0)
        
        audio_data = fp.read()
        base64_audio = base64.b64encode(audio_data).decode('utf-8')
        
        return f"data:audio/mp3;base64,{base64_audio}"
        
    except Exception as e:
        print(f"TTS Error: {e}")
        return None

def transcribe_audio(audio_file_path, lang_hint=None):
    """
    Legacy wrapper for speech_to_text.py logic.
    """
    from .speech_to_text import speech_to_text
    return speech_to_text(audio_file_path)

def save_audio_blob(audio_blob, filename):
    """
    Saves the received audio blob to a temporary file for processing.
    """
    filepath = os.path.join(TEMP_AUDIO_DIR, filename)
    with open(filepath, "wb") as f:
        f.write(audio_blob)
    return filepath
