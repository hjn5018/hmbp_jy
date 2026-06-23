from step_1_1 import OUT_DIR
from pathlib import Path

data = [
    "BEGIN:VCARD",
    "VERSION:3.0",
    "N;CHARSET=UTF-8:한;지뇽;;;",
    "FN:반가워요",
    "TEL;type=CELL:+82 10-1234-5678",
    "END:VCARD",
]

vcf = "\n".join(data)
with open(OUT_DIR / f"{Path(__file__).stem}.vcf", "w", 
          encoding="utf-8") as fp: # _IO.TextIOWrapper
    print(type(fp))
    fp.write(vcf)

import qrcode

img = qrcode.make(vcf)
img