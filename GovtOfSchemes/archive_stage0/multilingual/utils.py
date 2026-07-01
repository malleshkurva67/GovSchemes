# Utility functions for multilingual handling
import logging

logger = logging.getLogger(__name__)

def format_bot_response(text, results=[]):
    """
    Formats the final localized response for the frontend.
    Ensures that any raw technical data is cleaned up.
    """
    # Placeholder for advanced post-processing like entity highlighting
    return text.strip()

def log_interaction(query, detected_lang, response):
    """
    Logs user interaction for quality monitoring.
    """
    logger.info(f"Interaction: Query='{query}', Lang='{detected_lang}', Response='{response[:50]}...'")

def validate_iso_code(code):
    """
    Validates if a code is a supported ISO 639-1 code.
    """
    from .config import SUPPORTED_LANGUAGES
    return code in SUPPORTED_LANGUAGES
