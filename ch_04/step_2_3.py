import vobject

vcard = vobject.vCard(); # vobject.base.Component
fn = vcard.add("FN"); # vobject.base.ContentLine
fn.value = "반가워요, 지뇽이에요"
name = vcard.add("N")
name.value = vobject.vcard.Name(family="한", given="지뇽")

tel_cell = vcard.add("TEL")
tel_cell.value = "+82(10)1234-5678"
tel_cell.type_param = "CELL"
tel_work = vcard.add("TEL")
tel_work.value = "+82(2)9999-9999"
tel_work.type_param = "WORK"
print(vcard.serialize()); # str

email = vcard.add("EMAIL")
email.value = "email@example.com"
email.type_param = "WORK"

title = vcard.add("TITLE")
title.value = "(직책)학생"

org = vcard.add("ORG")
org.value = ["(직장)폴리텍, (부서)AI융합소프트웨어"]

url = vcard.add("URL")
url.value = "https://www.example.com"
print(vcard.serialize())

from pathlib import Path
from step_1_1 import OUT_DIR

with open(OUT_DIR / f"{Path(__file__).stem}.vcf", 'w',
          encoding="utf-8") as fp:
    fp.write(vcard.serialize())

import qrcode

qr = qrcode.make(vcard.serialize())
qr.save(OUT_DIR / f"{Path(__file__).stem}.png")