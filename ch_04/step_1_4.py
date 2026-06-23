import qrcode
from pathlib import Path
from step_1_1 import OUT_DIR

img_hello = qrcode.make("헬로, QR코드!@#") # qrcode.image.pil.PilImage
img_hello.save(OUT_DIR / f"{Path(__file__).stem}_hello.png")
img_youtube = qrcode.make("https://www.youtube.com") # qrcode.image.pil.PilImage
img_youtube.save(OUT_DIR / f"{Path(__file__).stem}_youtube.png")
qrcode.make()