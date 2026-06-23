from pathlib import Path
from google import genai
from step_1 import IN_DIR
from step_2_2 import read_text
from step_3_1 import translate_en_to_ko

def read_text_translated(path: Path) -> list:
    text_list = read_text(path)
    result = []
    for coords, text, prob in text_list:
        print(f"{text = }")
        resp = translate_en_to_ko(text)
        result.append((coords, resp, prob))
    return result

if __name__ == "__main__":
    path = IN_DIR / "ocr.jpg"
    print(read_text_translated(path))
    