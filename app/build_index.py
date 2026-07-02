import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

from app.catalog import load_catalog

catalog = load_catalog()

model = SentenceTransformer("all-MiniLM-L6-v2")

texts = []

for assessment in catalog:

    text = f"""
    Name: {assessment.get('name','')}

    Description:
    {assessment.get('description','')}

    Categories:
    {' '.join(assessment.get('keys', []))}

    Job Levels:
    {' '.join(assessment.get('job_levels', []))}
    """

    texts.append(text)

embeddings = model.encode(texts)

index = faiss.IndexFlatL2(embeddings.shape[1])

index.add(np.array(embeddings))

faiss.write_index(index, "app/faiss.index")

with open("app/catalog_vectors.json", "w", encoding="utf-8") as f:
    json.dump(catalog, f, indent=2)

print("Index built successfully!")