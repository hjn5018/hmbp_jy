import google.generativeai as genai

GEMINI_KEY = "YOUR_API_KEY"

genai.configure(api_key=GEMINI_KEY, transport="rest")

print(list(genai.list_models()))