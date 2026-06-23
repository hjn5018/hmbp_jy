import ollama
from step_1_1 import IN_DIR
from step_3_1 import extract_text_img

SYSTEM_PROMPT = (IN_DIR / "system.txt"
                 ).read_text(encoding="utf-8")

url = "https://www.koreaherald.com/view.php?ud=20240725050618"
text, img_url = extract_text_img(url)
msgs = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": text},
]

resp = ollama.chat(
    model="gemma2:9b",
    messages=msgs,
    options=dict(temperature=0.2),
)

msg_llm = dict(resp.get("message", {}))
msg_llm