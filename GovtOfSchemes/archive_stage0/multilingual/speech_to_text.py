# Whisper-based Speech-to-Text with Fallback & Error Handling
import whisper
import os
import logging
from multilingual.config import STT_MODE, WHISPER_MODEL

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load model globally only once if Whisper is enabled
model = None

if STT_MODE == "whisper":
    try:
        logger.info(f"Loading Whisper model '{WHISPER_MODEL}'...")
        model = whisper.load_model(WHISPER_MODEL)
        logger.info("Whisper model loaded successfully.")
    except Exception as e:
        logger.error(f"Failed to load Whisper model: {str(e)}")
        model = None

def speech_to_text(audio_path):
    """
    Transcribes audio to text using configured STT_MODE.
    Supports Whisper (Local), Sarvam (API), or Disabled.
    """
    if STT_MODE == "disabled":
        logger.info("STT is disabled.")
        return None

    if STT_MODE == "whisper":
        if model is None:
            logger.warning("Whisper model not initialized. STT failed.")
            return "Speech-to-Text is currently in fallback mode. Please configure Whisper or Sarvam."
            
        if not os.path.exists(audio_path):
            logger.error(f"Audio file not found: {audio_path}")
            return "Speech recognition failed: Audio file not found."

        try:
            logger.info(f"Transcribing audio from {audio_path}...")
            result = model.transcribe(audio_path)
            transcription = result.get("text", "").strip()
            logger.info("Transcription successful.")
            return transcription
        except Exception as e:
            logger.error(f"Whisper transcription error: {str(e)}")
            return f"Speech recognition failed: {str(e)}"

    if STT_MODE == "sarvam":
        logger.info("Sarvam STT requested (placeholder).")
        return "Sarvam STT integration placeholder"

    # Default fallback
    return "Speech-to-Text is currently in fallback mode. Please configure Whisper or Sarvam."
