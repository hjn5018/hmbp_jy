from docx import Document
from docx.shared import Pt
from pathlib import Path

doc = Document()
p1 = doc.add_paragraph()
run1 = p1.add_run("Hello, ")
run1.font.size = Pt(25)

run2 = p1.add_run("World!")
run2.font.bold = True

doc.save(f"{Path(__file__).parent / "output" / "hello_world.docx"}")