from pathlib import Path
import json
import pymupdf

SIZE = 250     
OVERLAP = 40    

chunks = []
for pdf in Path("data").glob("*.pdf"):
    with pymupdf.open(pdf) as doc:
        for page_no, page in enumerate(doc, 1):
            words = page.get_text().split()
            for start in range(0, len(words), SIZE - OVERLAP):
                text = " ".join(words[start:start + SIZE])
                chunks.append({"source": pdf.name, "page": page_no, "text": text})
                if start + SIZE >= len(words):
                    break

with open("chunks.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, ensure_ascii=False, indent=2)

print(len(chunks), "chunks saved")