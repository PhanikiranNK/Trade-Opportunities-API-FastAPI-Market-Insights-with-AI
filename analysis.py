import google.generativeai as genai

def set_gemini_api_key(api_key: str):
    genai.configure(api_key=api_key)

def get_model():
    return genai.GenerativeModel('gemini-2.5-pro')

async def analyze_with_llm(sector_name: str, market_data: str, api_key: str):
    set_gemini_api_key(api_key)
    model = get_model()
    prompt = f"Analyze the following data about {sector_name} sector in India:\n{market_data}\nGenerate a detailed markdown report with trade opportunities and trends."
    response = model.generate_content(prompt)
    return response.text if hasattr(response, 'text') else str(response)
