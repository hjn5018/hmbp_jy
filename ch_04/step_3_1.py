from PIL import Image
from qrcode.constants import ERROR_CORRECT_H
from qrcode import QRCode
from qrcode.image.styledpil import StyledPilImage
from step_1_1 import IN_DIR
from step_2_2 import OUT_2_2_VCF

with open(OUT_2_2_VCF, encoding="utf-8") as fp:
    vcf = fp.read()

qr = QRCode(
    error_correction=ERROR_CORRECT_H
)
# qr = QRCode()
qr.add_data(vcf)

logo = Image.open(IN_DIR / "phone.png")

img = qr.make_image(
    image_factory=StyledPilImage,
    embeded_image=logo,
    # embeded_image=IN_DIR / "phone.png",
)
img

# from qrcode.constants import ERROR_CORRECT_H
# qr = QRCode(
#     error_correction=ERROR_CORRECT_H  # 👈 required for embedded image
# )

