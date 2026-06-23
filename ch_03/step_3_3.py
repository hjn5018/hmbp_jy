from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from step_1_1 import IN_DIR, OUT_DIR
from step_3_2 import OUT_3_2

# 원본 이미지
img_raw = Image.open(OUT_3_2) # PIL.JpegImagePlugin.JpegImageFile


# 폰트
text = "2023년의 발리, 그 황홀헀던 순간들"
font = ImageFont.truetype(IN_DIR / "Pretendard-Bold.ttf", size=100)
left, top, right, bottom = font.getbbox(text)

# 텍스트 박스==================================================================
pad = 20
bg_width = pad + right + pad
bg_height = pad + bottom + pad


img_bg = Image.new("RGBA", size=img_raw.size) # PIL.Image.Image
draw_bg = ImageDraw.Draw(img_bg) # PIL.ImageDraw.ImageDraw
draw_bg.rectangle(xy=(0, 0, bg_width, bg_height), fill=(0, 0, 0, 200)) # PIL.ImageDraw.ImageDraw
# ============================================================================

img_final = Image.alpha_composite(img_raw.convert("RGBA"), img_bg) # 원본, 텍스트 박스 # PIL.Image.Image
draw_final = ImageDraw.Draw(img_final) # PIL.ImageDraw.ImageDraw
draw_final.text(xy=(pad, pad), text=text, fill=(255, 255, 255), font=font) # PIL.ImageDraw.ImageDraw
# ============================================================================

# 저장
type(img_final.convert("RGB")) # PIL.Image.Image
img_final.convert("RGB").save(OUT_DIR / f"{Path(__file__).stem}.jpg")