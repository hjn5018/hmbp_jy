import google.generativeai as genai

GEMINI_KEY = "YOUR_API_KEY"
GEMINI_MODEL = "gemini-3.5-flash"

genai.configure(api_key=GEMINI_KEY, transport="rest")
model = genai.GenerativeModel("gemini-3.5-flash")
chat: genai.ChatSession = model.start_chat()
resp = chat.send_message("google의 최신 모델이 뭐야?")
print(resp.text)
resp = chat.send_message("내가 한 이전 질문을 기억하니?")
print(resp.text)
print(chat.history)