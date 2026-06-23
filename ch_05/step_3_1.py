from google import genai

client = genai.Client(api_key="AIzaSyDsnGPR-jU9USs2sOJ82S5DfZqnb1cDXFs")

def translate_en_to_ko(text):
    # 2. 모델 실행 (현재 가장 안정적인 모델명 사용)
    response = client.models.generate_content(
        model="gemini-3.1-flash-lite-preview", 
        contents=f"Translate the following English text to Korean naturally: {text}. Must return the exact translated result only."
    )
    return response.text

# 실행 테스트
if __name__ == "__main__":
    english_text = "Today's lunch is gonna be delicious!"
    result = translate_en_to_ko(english_text)

    print(f"번역 결과: {result}")