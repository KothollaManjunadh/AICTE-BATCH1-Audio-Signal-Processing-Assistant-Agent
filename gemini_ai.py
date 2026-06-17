import google.generativeai as genai
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-Flash")

def get_ai_response(prompt):
    response = model.generate_content(prompt)
    return response.text
