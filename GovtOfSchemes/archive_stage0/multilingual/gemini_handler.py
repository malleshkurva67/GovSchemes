# Gemini reasoning engine for multilingual queries
import google.generativeai as genai
from .config import GEMINI_API_KEY
import logging

logger = logging.getLogger(__name__)

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

def generate_multilingual_response(query, context, source_lang):
    """
    Generate a reasoning response using Gemini, aware of the user's source language.
    Thinking happens in English, reasoning is optimized for the local context.
    """
    if not GEMINI_API_KEY:
        return "Reasoning engine (Gemini) requires an API key in the .env file."
        
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        
        # System instructions specialized for Indian contexts
        prompt = f"""
        User Query (English-Translated): '{query}'
        User's Native Language: '{source_lang}' 
        Previous Context: {context.get('last_scheme', {}).get('scheme_name', 'None')}
        
        Task: Provide a helpful and conversational response about Indian government schemes based on the query.
        Keep the response in ENGLISH for now (it will be translated by the next step).
        Focus on key details like eligibility, benefits, and how to apply.
        Keep the reasoning clear and high-fidelity.
        """
        
        response = model.generate_content(prompt)
        return response.text.strip()
        
    except Exception as e:
        logger.error(f"Gemini Handler error: {e}")
        return "I encountered an error while searching for schemes. Please try again."

if __name__ == "__main__":
    # Test
    print(generate_multilingual_response("What is PM Kisan sammani nidhi?", {}, "hi"))
