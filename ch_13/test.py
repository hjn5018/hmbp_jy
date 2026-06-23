import ollama

msgs = [
    {"role": "system", "content": "입력된 텍스트를 한국어로 번역해주세요."},
    {"role": "user", "content": "Hello, World!"},
]

resp = ollama.chat(model="gemma2:9b", messages=msgs)

from pprint import pprint

pprint(dict(resp))
pprint(dict(resp['message']))