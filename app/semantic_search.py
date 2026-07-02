import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from pathlib import Path

BASE_DIR = Path(__file__).parent

model = SentenceTransformer("all-MiniLM-L6-v2")

index = faiss.read_index(str(BASE_DIR / "faiss.index"))

with open(BASE_DIR / "catalog_vectors.json", "r", encoding="utf-8") as f:
    catalog = json.load(f)


def semantic_search(query: str, limit: int = 10):
    embedding = model.encode([query])

    distances, indices = index.search(
        np.array(embedding, dtype=np.float32),
        limit
    )

    return [catalog[i] for i in indices[0]]