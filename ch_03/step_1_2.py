from PIL import Image
from PIL import ImageDraw
from step_1_1 import IMG_DIR

img = Image.open(IMG_DIR / "img_001.jpg"); # PIL.JpegImagePlugin.JpegImageFile
print(f"{img.size=}, {img.format=}, {img.mode=}")
img

draw = ImageDraw.Draw(img)
draw.text(
    xy=(10, 100),
    text="Hello World!",
    # fill=(255, 255, 255),
    # fill=(0, 0, 0),
    # fill=255,
    font_size=100,
)
img