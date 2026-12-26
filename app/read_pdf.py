from pathlib import Path
import pymupdf

pdfs = list(Path("data").glob("*.pdf"))
print("PDFs found:", len(pdfs))

with pymupdf.open(pdfs[0]) as doc:
    print("File:", pdfs[0].name)
    print("Pages:", len(doc))
    print(doc[0].get_text())