import google.generativeai as genai
from prompts import (
    BUG_DETECTION_PROMPT,
    CODE_IMPROVEMENT_PROMPT,
    SECURITY_PROMPT,
    PERFORMANCE_PROMPT,
    FULL_REVIEW_PROMPT
)

def setup_gemini(api_key):
    genai.configure(api_key=api_key)
    return genai.GenerativeModel('gemini-pro')

def review_code(code, language, review_type, api_key):
    if not code.strip():
        return "⚠️ Please paste some code to review!"
    if not api_key:
        return "⚠️ Please enter your Gemini API key!"

    prompt_map = {
        'bugs': BUG_DETECTION_PROMPT,
        'improvements': CODE_IMPROVEMENT_PROMPT,
        'security': SECURITY_PROMPT,
        'performance': PERFORMANCE_PROMPT,
        'full': FULL_REVIEW_PROMPT
    }

    prompt_template = prompt_map.get(review_type, FULL_REVIEW_PROMPT)
    prompt = prompt_template.format(code=code, language=language)

    try:
        model = setup_gemini(api_key)
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"❌ Error: {str(e)}\nPlease check your API key!"

def get_code_stats(code):
    lines = code.split('\n')
    return {
        'total_lines': len(lines),
        'code_lines': len([l for l in lines if l.strip()
                          and not l.strip().startswith('#')]),
        'comment_lines': len([l for l in lines if l.strip().startswith('#')]),
        'blank_lines': len([l for l in lines if not l.strip()]),
        'characters': len(code)
    }