import google.generativeai as genai

genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel("gemini-3.5-flash")
response = model.generate_content("최신 모델이 뭐야?")
print(response.text)