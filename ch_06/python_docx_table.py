from docx import Document

doc = Document()
table = doc.add_table(rows=3, cols=2, style="Table Grid")
idx = 1
for tr in table.rows:
    for td in tr.cells:
        p_cell = td.paragraphs[0]
        p_cell.add_run(f"{idx}")
        idx += 1

from pathlib import Path
doc.save(f"{Path(__file__).parent / "output" / "table.docx"}")