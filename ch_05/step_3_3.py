from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from step_1 import IN_DIR, OUT_DIR
from step_3_2 import read_text_translated

OUT_3_3 = OUT_DIR / f"{Path(__file__).stem}.jpg"
PROB = 0.75

def read_text_and_fill_area(path: Path):
    parsed = read_text_translated(path)
    img = Image.open(path)
    draw = ImageDraw.Draw(img, "RGBA")
    font = ImageFont.truetype(IN_DIR / "Pretendard-Bold.ttf", size=60)
    for row in parsed:
        bbox, text, prob = row
        draw.polygon(
            bbox,
            fill=(255, 0, 0, 100) if prob > PROB else (0, 255, 0, 100),
        )
        draw.text(xy=bbox[0], text=text, fill=(255, 255, 255), font=font)
    img.save(OUT_3_3)

if __name__ == "__main__":
    path = IN_DIR / "ocr.jpg"
    read_text_and_fill_area(path)
