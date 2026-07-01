# Preprocessing & Normalization for Indian languages and mixed text
import re
import logging

logger = logging.getLogger(__name__)

def preprocess_query(text):
    """
    Cleans and prepares input for translation and reasoning.
    Handles extra spaces, HTML tags, and common punctuation.
    """
    if not text:
        return ""
        
    try:
        # Step 1: Strip HTML tags
        text = re.sub(r'<[^>]+>', '', text)
        
        # Step 2: Normalize whitespaces
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Step 3: Handle basic punctuation cleanup
        text = re.sub(r'[!?.]+$', '', text)
        
    except Exception as e:
        logger.error(f"Preprocessing error: {e}")
        
    return text

def normalize_response(text):
    """
    Final cleanup for localized response before UI display.
    Converts markdown bullets to HTML lists and handles newlines consistently.
    """
    if not text:
        return ""
        
    # Step 1: Remove LLM meta-text (e.g., "The translation is:")
    text = re.sub(r'^(Translation:|Hindi Translation:|Telugu Translation:)\s*', '', text, flags=re.IGNORECASE)
    
    # Step 2: Basic cleaning of escaped characters and markdown markers
    text = text.replace('\\n', '<br>')
    text = re.sub(r'#{1,6}\s*', '', text) # Remove headers
    text = re.sub(r'\*{2,}', '', text) # Remove bold/italic markers (** or ***)
    
    # Step 3: Convert Bullets and Lists to HTML
    lines = text.split('\n')
    in_list = False
    new_lines = []
    
    for line in lines:
        line = line.strip()
        if not line:
            if in_list:
                new_lines.append('</ul>')
                in_list = False
            continue
            
        # Match bullets (*, -, +) or numbered lists (1., 2.)
        match_bullet = re.match(r'^[\*\-\+]\s+(.*)', line)
        match_numbered = re.match(r'^\d+\.\s+(.*)', line)
        
        if match_bullet or match_numbered:
            content = match_bullet.group(1) if match_bullet else match_numbered.group(1)
            if not in_list:
                new_lines.append('<ul class="scheme-list">')
                in_list = True
            new_lines.append(f'<li>{content.strip()}</li>')
        else:
            if in_list:
                new_lines.append('</ul>')
                in_list = False
            new_lines.append(line)
            
    if in_list:
        new_lines.append('</ul>')
        
    # Step 4: Final formatting (Newlines to <br>)
    final_html = ""
    for l in new_lines:
        if l.startswith('<'):
            final_html += l
        else:
            final_html += l + '<br>'
            
    # Clean up: Merge multiple <br>, remove duplicate spaces
    final_html = re.sub(r'(<br>\s*){2,}', '<br>', final_html)
    final_html = re.sub(r' {2,}', ' ', final_html)
    
    return final_html.strip()
