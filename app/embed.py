import json
import numpy as np
from sentence_transformers import SentenceTransformer

with open("chunks.json", encoding="utf-8") as f:
    chunks = json.load(f)

model = SentenceTransformer("BAAI/bge-small-en-v1.5")
texts = [c["text"] for c in chunks]

vectors = model.encode(texts, normalize_embeddings=True, show_progress_bar=True)
np.save("embeddings.npy", vectors)

print(len(chunks), "chunks ->", vectors.shape)