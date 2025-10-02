import google.generativeai as genai

def set_gemini_api_key(api_key: str):
    genai.configure(api_key=api_key)

def get_model():
    return genai.GenerativeModel('gemini-2.5-pro')

async def fetch_market_data(sector_name: str, api_key: str):
    set_gemini_api_key(api_key)
    model = get_model()
    prompt = f"Gather recent market news and trends for the {sector_name} sector in India. Provide concise bullet points with key insights."
    response = model.generate_content(prompt)
    return response.text if hasattr(response, 'text') else str(response)
